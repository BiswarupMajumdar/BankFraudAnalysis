# fraud_engine.py Documentation (Beginner Friendly)

# 1. Why did we create this file?

Imagine a bank gets thousands of transactions every day.

Some transactions are normal.

Example:

```text
₹300 on Swiggy
₹800 on Amazon
₹500 Uber ride
```

But some transactions look suspicious.

Example:

```text
₹19,000 withdrawn at 2 AM
₹18,500 spent suddenly
5 transactions in 1 minute
```

A human cannot manually check thousands of transactions every second.

So what do banks do?

✅ They use a **Fraud Detection Engine**

This file acts like a **mini bank police officer**.

Its job is:

```text
Read transactions
      ↓
Check suspicious behaviour
      ↓
Give risk score
      ↓
Mark Fraud YES or NO
```

---

# 2. What does this file do?

It reads:

```text
data/transactions.csv
```

Then checks many fraud rules.

Then creates:

```text
Risk Score
Fraud Flag
Fraud Reason
```

Example:

| Amount | Risk | Fraud |
|--------|------|--------|
| ₹500 | 0 | NO |
| ₹18,000 | 90 | YES |

---

# 3. Real-Life Example

Imagine your mom usually spends:

```text
₹300–₹1000
```

Suddenly at:

```text
2 AM
```

she spends:

```text
₹19,500 at ATM
```

Would that feel suspicious?

YES.

That is exactly what this system checks.

---

# 4. Full Code

```python
import pandas as pd


def detect_fraud():

    # Load CSV file
    df = pd.read_csv(
        "data/transactions.csv"
    )

    # Convert time column
    df["Transaction_Time"] = pd.to_datetime(
        df["Transaction_Time"]
    )

    fraud_flags = []
    risk_scores = []
    reasons_list = []

    # Customer average spending
    avg_spending = (
        df.groupby("Customer_ID")["Amount"]
        .mean()
        .to_dict()
    )

    # Sort by customer and time
    df = df.sort_values(
        by=["Customer_ID", "Transaction_Time"]
    )

    for i in range(len(df)):

        row = df.iloc[i]

        score = 0
        reasons = []

        customer_id = row["Customer_ID"]
        amount = row["Amount"]
        location = row["Location"]
        merchant = row["Merchant"]
        transaction_time = row["Transaction_Time"]

        # Rule 1
        if amount > 15000:
            score += 50
            reasons.append(
                "High transaction amount"
            )

        # Rule 2
        if 0 <= transaction_time.hour <= 4:
            score += 25
            reasons.append(
                "Night transaction"
            )

        # Rule 3
        recent_transactions = df[
            (
                df["Customer_ID"]
                == customer_id
            )
            &
            (
                df["Transaction_Time"]
                >= transaction_time
                - pd.Timedelta(minutes=1)
            )
            &
            (
                df["Transaction_Time"]
                <= transaction_time
            )
        ]

        if len(recent_transactions) > 3:
            score += 35
            reasons.append(
                "High frequency transaction"
            )

        # Rule 4
        customer_avg = avg_spending.get(
            customer_id,
            amount
        )

        if amount > 2.5 * customer_avg:
            score += 40
            reasons.append(
                "Unusual spending spike"
            )

        # Rule 5
        suspicious_merchants = [
            "ATM"
        ]

        if merchant in suspicious_merchants:
            score += 20
            reasons.append(
                "Suspicious merchant"
            )

        # Rule 6
        risky_locations = [
            "Delhi"
        ]

        if location in risky_locations:
            score += 20
            reasons.append(
                "High-risk location"
            )

        fraud_flags.append(
            "YES"
            if score >= 80
            else "NO"
        )

        risk_scores.append(score)

        reasons_list.append(
            ", ".join(reasons)
            if reasons
            else "Normal Transaction"
        )

    df["Risk_Score"] = risk_scores
    df["Fraud_Flag"] = fraud_flags
    df["Fraud_Reason"] = reasons_list

    return df
```

---

# 5. Step-by-Step Flow

```text
Load CSV file
        ↓
Read all transactions
        ↓
Check fraud rules
        ↓
Calculate risk score
        ↓
Mark YES / NO
        ↓
Return final fraud report
```

---

# 6. Line-by-Line Explanation

## Read CSV

```python
df = pd.read_csv(
    "data/transactions.csv"
)
```

Reads transaction file.

Example:

| ID | Amount |
|----|--------|
| 1 | 500 |
| 2 | 18000 |

---

## Convert Time

```python
pd.to_datetime()
```

Turns text time into real time.

Example:

Before:

```text
"2026-05-20 02:30:00"
```

After:

Python understands:

```text
2 AM
hour = 2
```

---

## Empty Lists

```python
fraud_flags = []
risk_scores = []
reasons_list = []
```

These are storage boxes.

They store:

```text
YES/NO
Risk score
Reason
```

---

## Average Spending

```python
avg_spending
```

Finds average money spent by each customer.

Example:

Customer 5 usually spends:

```text
₹1000
```

Suddenly:

```text
₹18,000
```

Looks suspicious.

---

# 7. Fraud Rules

## Rule 1: High Amount

```python
if amount > 15000
```

Large transactions are risky.

Example:

```text
₹18,500
```

Risk:

```text
+50
```

---

## Rule 2: Night Transaction

```python
0 <= hour <= 4
```

Late night transactions are suspicious.

Example:

```text
2:30 AM
```

Risk:

```text
+25
```

---

## Rule 3: High Frequency Transactions

Checks:

```text
Many transactions
within 1 minute
```

Example:

```text
5 ATM withdrawals
in 1 minute
```

Risk:

```text
+35
```

---

## Rule 4: Spending Spike

Example:

Usually:

```text
₹1000
```

Suddenly:

```text
₹17,000
```

Risk:

```text
+40
```

---

## Rule 5: Suspicious Merchant

ATM withdrawals are riskier.

Example:

```text
ATM
```

Risk:

```text
+20
```

---

## Rule 6: Risky Location

Certain places may be risky.

Example:

```text
Delhi
```

Risk:

```text
+20
```

---

# 8. Final Fraud Decision

```python
if score >= 80
```

Then:

```text
Fraud = YES
```

Else:

```text
Fraud = NO
```

Example:

```text
High Amount = 50
Night = 25
ATM = 20

Total = 95
```

Result:

```text
YES
```

---

# 9. Output Columns

After running, new columns are added.

| Column | Meaning |
|--------|----------|
| Risk_Score | Fraud score |
| Fraud_Flag | YES or NO |
| Fraud_Reason | Why suspicious |

Example:

| Amount | Score | Fraud | Reason |
|--------|------|--------|---------|
| 18000 | 95 | YES | High amount, ATM |

---

# 10. Final Flow

```text
transactions.csv
        ↓
fraud_engine.py
        ↓
Rules Applied
        ↓
Risk Score Calculated
        ↓
Fraud YES / NO
        ↓
Final Report Returned
```

---

# 11. Interview Explanation 

**Question:** How does your fraud engine work?

**Answer:**

> I developed a rule-based fraud detection engine using Python and Pandas. It analyzes transaction data using multiple criteria such as transaction amount, spending spikes, night activity, suspicious merchants, risky locations, and rapid transactions. Based on cumulative risk scoring, the system flags potentially fraudulent transactions.

---

# 12. One-Line Easy Explanation

> This file acts like a bank security guard that checks whether a transaction looks suspicious.
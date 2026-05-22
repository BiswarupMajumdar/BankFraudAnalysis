# main.py Documentation (Beginner Friendly)

# 1. Why did we create this file?

Imagine you own a factory.

Inside the factory:

- One machine creates raw materials
- Another machine checks quality
- Another machine packs final products

But someone needs to:

```text
Start everything
Run everything
Connect everything
```

That person is the **manager**.

Our `main.py` is the **manager of the whole project**.

It controls:

```text
transactions.csv
        ↓
fraud_engine.py
        ↓
fraud_report.csv
```

Without `main.py`, we would need to manually run many files.

Instead:

```text
Run one file
Everything happens automatically
```

---

# 2. What does this file do?

It performs these steps:

```text
Start project
      ↓
Run fraud engine
      ↓
Get fraud results
      ↓
Save report
      ↓
Show summary
```

---

# 3. Real-Life Example

Imagine your teacher says:

> Check exam papers and prepare result.

What happens?

```text
Take exam papers
        ↓
Check marks
        ↓
Calculate total
        ↓
Create report card
        ↓
Show final result
```

That is exactly what `main.py` does.

---

# 4. Full Code

```python
import os

from src.fraud_engine import (
    detect_fraud
)


def run_pipeline():

    print(
        "\n🚀 Starting Fraud Detection...\n"
    )

    # Run fraud detection
    result_df = detect_fraud()

    print(
        "✅ Fraud Detection Completed\n"
    )

    # Create output folder
    if not os.path.exists(
        "output"
    ):
        os.makedirs(
            "output"
        )

    output_path = (
        "output/fraud_report.csv"
    )

    # Save report
    result_df.to_csv(
        output_path,
        index=False
    )

    print(
        f"📁 Report saved at: "
        f"{output_path}"
    )

    # Summary
    total = len(result_df)

    frauds = len(
        result_df[
            result_df[
                "Fraud_Flag"
            ] == "YES"
        ]
    )

    fraud_rate = round(
        (frauds / total) * 100,
        2
    )

    print(
        "\n📊 FINAL SUMMARY"
    )

    print("----------------")

    print(
        f"Total Transactions: "
        f"{total}"
    )

    print(
        f"Fraud Transactions: "
        f"{frauds}"
    )

    print(
        f"Fraud Rate: "
        f"{fraud_rate}%"
    )


if __name__ == "__main__":
    run_pipeline()
```

---

# 5. Step-by-Step Flow

```text
Start Program
        ↓
Call Fraud Engine
        ↓
Analyze Transactions
        ↓
Get Fraud Result
        ↓
Save CSV Report
        ↓
Show Summary
```

---

# 6. Line-by-Line Explanation

## Import OS

```python
import os
```

Used for working with folders.

Why?

Because we want:

```text
output/
```

folder to be created automatically.

Without this:

```text
OSError
```

may happen.

---

## Import Fraud Engine

```python
from src.fraud_engine import detect_fraud
```

This imports our fraud detection function.

Think of it like:

```text
Hey fraud_engine,
please come help me.
```

Now `main.py` can use:

```python
detect_fraud()
```

---

## Create Function

```python
def run_pipeline():
```

This is the main workflow function.

Pipeline means:

```text
Step 1
Step 2
Step 3
```

Everything happens in sequence.

---

## Starting Message

```python
print(
    "\n🚀 Starting Fraud Detection...\n"
)
```

Just tells user:

```text
Project has started
```

---

## Run Fraud Engine

```python
result_df = detect_fraud()
```

MOST IMPORTANT LINE.

This calls:

```text
fraud_engine.py
```

What happens?

```text
transactions.csv loaded
        ↓
fraud rules checked
        ↓
risk score created
        ↓
fraud detected
```

Then result comes back.

Stored in:

```python
result_df
```

Think of this as:

```text
final checked report
```

---

## Create Output Folder

```python
if not os.path.exists("output"):
```

Checks:

```text
Does output folder exist?
```

If NO:

```python
os.makedirs("output")
```

creates it automatically.

---

## Output File Path

```python
output_path = (
    "output/fraud_report.csv"
)
```

Tells Python:

```text
Save report here
```

---

## Save Report

```python
result_df.to_csv(
    output_path,
    index=False
)
```

Converts result table into CSV file.

Creates:

```text
output/fraud_report.csv
```

This file contains:

```text
Risk Score
Fraud YES/NO
Fraud Reason
```

---

## Total Transactions

```python
total = len(result_df)
```

Counts:

```text
How many rows?
```

Example:

```text
1000 transactions
```

---

## Fraud Count

```python
frauds = len(
    result_df[
        result_df[
            "Fraud_Flag"
        ] == "YES"
    ]
)
```

Counts:

```text
How many frauds?
```

Example:

```text
180 fraud transactions
```

---

## Fraud Rate

```python
fraud_rate = round(
    (frauds / total) * 100,
    2
)
```

Formula:

:contentReference[oaicite:0]{index=0}

Example:

```text
200 frauds
1000 total
```

Result:

```text
20%
```

---

## Final Summary

Prints:

```text
Total Transactions
Fraud Transactions
Fraud Rate
```

Example:

```text
📊 FINAL SUMMARY

Total Transactions: 1000
Fraud Transactions: 214
Fraud Rate: 21.4%
```

---

## Main Entry Point

```python
if __name__ == "__main__":
```

Means:

```text
Run only if this file
is executed directly
```

Then:

```python
run_pipeline()
```

starts everything.

---

# 7. Final Workflow

```text
main.py
    ↓
detect_fraud()
    ↓
Read transactions.csv
    ↓
Apply fraud rules
    ↓
Generate report
    ↓
Save fraud_report.csv
    ↓
Show summary
```

---

# 8. Why is main.py important?

Without `main.py`:

❌ Run multiple files manually

With `main.py`:

✅ One-click execution

Just run:

```bash
python main.py
```

Everything works automatically.

---

# 9. Interview Explanation

**Question:** What is the purpose of main.py?

**Answer:**

> `main.py` acts as the orchestration layer of my fraud detection pipeline. It executes the fraud engine, generates the processed fraud report, stores the output CSV, and displays important project metrics such as total transactions, fraud count, and fraud percentage.

---

# 10. One-Line Easy Explanation

> `main.py` is the manager of the project that runs everything automatically.
import pandas as pd


def detect_fraud():

    # -------------------------
    # Load CSV file
    # -------------------------
    df = pd.read_csv(
        "data/transactions.csv"
    )

    # -------------------------
    # Convert time column
    # -------------------------
    df["Transaction_Time"] = pd.to_datetime(
        df["Transaction_Time"]
    )

    # -------------------------
    # Result storage
    # -------------------------
    fraud_flags = []
    risk_scores = []
    reasons_list = []

    # -------------------------
    # Customer avg spending
    # -------------------------
    avg_spending = (
        df.groupby("Customer_ID")["Amount"]
        .mean()
        .to_dict()
    )

    # Sort for time analysis
    df = df.sort_values(
        by=["Customer_ID", "Transaction_Time"]
    )

    # -------------------------
    # Fraud Logic
    # -------------------------
    for i in range(len(df)):

        row = df.iloc[i]

        score = 0
        reasons = []

        customer_id = row["Customer_ID"]
        amount = row["Amount"]
        location = row["Location"]
        merchant = row["Merchant"]
        transaction_time = row["Transaction_Time"]

        # Rule 1: High Amount
        if amount > 15000:
            score += 50
            reasons.append(
                "High transaction amount"
            )

        # Rule 2: Night Transaction
        if 0 <= transaction_time.hour <= 4:
            score += 25
            reasons.append(
                "Night transaction"
            )

        # Rule 3: Rapid Transactions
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

        # Rule 4: Spending Spike
        customer_avg = avg_spending.get(
            customer_id,
            amount
        )

        if amount > 2.5 * customer_avg:
            score += 40
            reasons.append(
                "Unusual spending spike"
            )

        # Rule 5: Suspicious Merchant
        suspicious_merchants = [
            "ATM"
        ]

        if merchant in suspicious_merchants:
            score += 20
            reasons.append(
                "Suspicious merchant"
            )

        # Rule 6: High Risk Location
        risky_locations = [
            "Delhi"
        ]

        if location in risky_locations:
            score += 20
            reasons.append(
                "High-risk location"
            )

        # Final Fraud Decision
        fraud_flags.append(
            "YES" if score >= 80 else "NO"
        )

        risk_scores.append(score)

        reasons_list.append(
            ", ".join(reasons)
            if reasons
            else "Normal Transaction"
        )

    # Add new columns
    df["Risk_Score"] = risk_scores
    df["Fraud_Flag"] = fraud_flags
    df["Fraud_Reason"] = reasons_list

    return df
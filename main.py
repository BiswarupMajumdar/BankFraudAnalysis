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
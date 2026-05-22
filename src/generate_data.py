import pandas as pd
import random
from datetime import datetime, timedelta
import os


def generate_data(n=1000):

    if not os.path.exists("data"):
        os.makedirs("data")

    data = []

    locations = ["Kolkata", "Delhi", "Mumbai", "Bangalore"]
    merchants = ["Amazon", "Flipkart", "Swiggy", "ATM", "Uber"]

    for i in range(n):

        data.append({
            "Transaction_ID": i + 1,
            "Customer_ID": random.randint(1, 50),
            "Amount": round(random.uniform(100, 20000), 2),
            "Transaction_Time": datetime.now() - timedelta(
                minutes=random.randint(0, 20000)
            ),
            "Merchant": random.choice(merchants),
            "Location": random.choice(locations)
        })

    df = pd.DataFrame(data)

    df.to_csv("data/transactions.csv", index=False)

    print("✅ Data Generated Successfully!")


if __name__ == "__main__":
    generate_data()
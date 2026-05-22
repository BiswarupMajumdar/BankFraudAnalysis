# generate_data.py Documentation (Beginner Friendly)

# 1. Why did we create this file?

Imagine you are building a fraud detection system.

But there is a problem:

❌ We don't have real banking transaction data.

Banks do not publicly share customer transaction data because it contains sensitive information.

So what do we do?

✅ We create **fake banking transaction data** that looks real.

This file automatically generates:

- Customer IDs
- Transaction amounts
- Transaction time
- Merchant names
- Locations

And saves everything inside:

```text
data/transactions.csv
```

This fake data will later be used by our fraud detection system.

---

# 2. Real Life Example

Imagine a school teacher wants to teach students how a bank works.

But the teacher cannot use real bank records.

So the teacher creates fake examples like:

| Customer | Amount | Merchant |
|----------|--------|-----------|
| 1 | ₹500 | Amazon |
| 2 | ₹18000 | ATM |
| 3 | ₹250 | Swiggy |

That is exactly what our code does.

---

# 3. Full Code

```python
import pandas as pd
import random
from datetime import datetime, timedelta
import os


def generate_data(n=1000):

    data = []

    locations = [
        "Kolkata",
        "Delhi",
        "Mumbai",
        "Bangalore"
    ]

    merchants = [
        "Amazon",
        "Flipkart",
        "Swiggy",
        "ATM",
        "Uber"
    ]

    for i in range(n):

        customer_id = random.randint(1, 50)

        amount = round(
            random.uniform(100, 20000),
            2
        )

        transaction_time = (
            datetime.now()
            -
            timedelta(
                minutes=random.randint(
                    0,
                    20000
                )
            )
        )

        data.append({

            "Transaction_ID": i,

            "Customer_ID": customer_id,

            "Amount": amount,

            "Transaction_Time":
            transaction_time,

            "Merchant":
            random.choice(merchants),

            "Location":
            random.choice(locations)

        })

    if not os.path.exists("data"):
        os.makedirs("data")

    df = pd.DataFrame(data)

    df.to_csv(
        "data/transactions.csv",
        index=False
    )

    print(
        "Data Generated Successfully!"
    )


if __name__ == "__main__":
    generate_data()
```

---

# 4. Line-by-Line Explanation

## Import Libraries

```python
import pandas as pd
```

We use **Pandas** to create tables.

Think of Pandas like Excel inside Python.

---

```python
import random
```

Used to generate random values.

Example:

Instead of always:

```text
Amount = 500
```

we get:

```text
₹4567
₹12999
₹250
```

---

```python
from datetime import datetime, timedelta
```

Used for date and time.

Example:

Transaction happened:

```text
Today
Yesterday
2 hours ago
```

---

```python
import os
```

Used to create folders automatically.

If `data/` folder doesn't exist:

```text
OSError
```

This fixes that.

---

## Function Creation

```python
def generate_data(n=1000):
```

We create a function.

`n=1000` means:

Generate **1000 transactions**.

You can also do:

```python
generate_data(500)
```

for 500 rows.

---

## Empty List

```python
data = []
```

We create an empty basket.

Every transaction will go inside this basket.

Example:

```text
Transaction 1
Transaction 2
Transaction 3
```

---

## Locations

```python
locations = [
    "Kolkata",
    "Delhi",
    "Mumbai",
    "Bangalore"
]
```

Random cities.

---

## Merchants

```python
merchants = [
    "Amazon",
    "Flipkart",
    "Swiggy",
    "ATM",
    "Uber"
]
```

Places where transactions happen.

---

## Loop

```python
for i in range(n):
```

Run again and again.

If:

```python
n = 1000
```

Then:

```text
1000 transactions created
```

---

## Customer ID

```python
customer_id = random.randint(1, 50)
```

Creates customer numbers.

Example:

```text
Customer 12
Customer 48
Customer 3
```

---

## Amount

```python
amount = round(
    random.uniform(100, 20000),
    2
)
```

Random money amount.

Example:

```text
₹150
₹5000
₹18234
```

---

## Time

```python
transaction_time = (
    datetime.now()
    -
    timedelta(
        minutes=random.randint(
            0,
            20000
        )
    )
)
```

Creates old timestamps.

Example:

```text
5 minutes ago
3 hours ago
2 days ago
```

---

## Save Transaction

```python
data.append({})
```

Put transaction inside basket.

---

## Create DataFrame

```python
df = pd.DataFrame(data)
```

Convert basket → table.

---

## Save CSV

```python
df.to_csv(
    "data/transactions.csv",
    index=False
)
```

Save file.

Output:

```text
data/transactions.csv
```

---

# 5. Final Flow

```text
Code Runs
    ↓
Random Data Created
    ↓
Stored in List
    ↓
Converted into Table
    ↓
Saved as CSV
```

---

# 6. Interview Explanation

**Question:** Why did you create generate_data.py?

**Answer:**

> Since real banking datasets are difficult to access due to privacy concerns, I built a synthetic transaction generator using Python to simulate real-world banking transactions for fraud detection testing.

---

# 7. One-Line Easy Explanation

> This file creates fake bank transaction data automatically.
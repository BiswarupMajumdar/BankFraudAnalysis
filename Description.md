# app.py Documentation (Beginner Friendly)

# 1. Why did we create this file?

Imagine a bank manager gets a fraud report.

The report may contain:

```text
1000 rows
200 frauds
Lots of numbers
```

Looking at raw CSV files is boring and confusing.

Example:

```text
Customer_ID | Amount | Fraud
1           | 15000  | YES
2           | 400    | NO
3           | 19000  | YES
```

Hard to understand quickly.

So we build a **dashboard**.

A dashboard helps us:

✅ See important numbers quickly  
✅ See fraud cases visually  
✅ Analyze merchant trends  
✅ Analyze locations  
✅ Download reports

This file:

```text
app.py
```

creates a **web application dashboard** using **Streamlit**.

---

# 2. What does this file do?

It performs:

```text
Read fraud_report.csv
        ↓
Calculate KPIs
        ↓
Show fraud table
        ↓
Show charts
        ↓
Allow report download
```

---

# 3. Real Life Example

Imagine your teacher gives marks of 100 students.

Instead of:

```text
Huge Excel sheet
```

Teacher creates:

```text
Total students = 100
Passed = 90
Failed = 10
Graph of marks
```

Easy to understand.

That is exactly what our dashboard does.

---

# 4. Project Flow

```text
transactions.csv
        ↓
fraud_engine.py
        ↓
fraud_report.csv
        ↓
app.py (dashboard)
```

---

# 5. Full Code

(Place your full `app.py` code here)

---

# 6. Import Libraries

## Streamlit

```python
import streamlit as st
```

Streamlit is used to build web apps.

Think of Streamlit as:

```text
Python → Website
```

Without HTML/CSS.

Example:

Instead of coding:

```html
<div>
```

we simply write:

```python
st.title()
```

Easy.

---

## Pandas

```python
import pandas as pd
```

Used to work with data tables.

Think:

```text
Excel inside Python
```

---

# 7. Page Configuration

```python
st.set_page_config(
    page_title="Banking Fraud Dashboard",
    page_icon="🏦",
    layout="wide"
)
```

This sets page settings.

---

## page_title

```python
page_title="Banking Fraud Dashboard"
```

Browser tab name.

Example:

```text
Chrome Tab:
Banking Fraud Dashboard
```

---

## page_icon

```python
page_icon="🏦"
```

Shows icon in tab.

Example:

```text
🏦 Banking Fraud Dashboard
```

---

## layout

```python
layout="wide"
```

Makes dashboard full-screen.

Without this:

```text
Small centered dashboard
```

With this:

```text
Full width dashboard
```

---

# 8. Dashboard Title

```python
st.title(
    "🏦 Banking Transaction Fraud Dashboard"
)
```

Creates big heading.

Appears like:

```text
🏦 Banking Transaction Fraud Dashboard
```

---

## Markdown Description

```python
st.markdown()
```

Used for subtitle.

Example:

```text
Real-Time Fraud Analysis using Python + Pandas + Streamlit
```

---

# 9. Load Data Function

```python
@st.cache_data
```

VERY IMPORTANT.

Caching means:

```text
Load once
Reuse again
```

Without caching:

```text
CSV loads again and again
```

Slow.

With caching:

```text
Fast dashboard
```

---

## Function

```python
def load_data():
```

Purpose:

```text
Load fraud report
```

---

## Read CSV

```python
pd.read_csv()
```

Reads:

```text
output/fraud_report.csv
```

This file contains:

```text
Fraud_Flag
Risk_Score
Fraud_Reason
```

---

## Convert Time

```python
pd.to_datetime()
```

Converts text → actual datetime.

Example:

Before:

```text
"2026-05-22 14:30"
```

After:

Python understands:

```text
hour
date
minute
```

---

## Exception Handling

```python
except:
```

If file not found:

Dashboard should not crash.

Instead:

```text
Empty DataFrame
```

---

# 10. No Data Warning

```python
if df.empty:
```

Checks:

```text
Is report file empty?
```

If YES:

```python
st.warning()
```

Shows message:

```text
Run main.py first
```

---

# 11. KPIs

KPI means:

```text
Key Performance Indicator
```

Important business numbers.

Example:

```text
Sales
Profit
Fraud count
```

---

## Total Transactions

```python
len(df)
```

Counts:

```text
Total rows
```

Example:

```text
1000 transactions
```

---

## Fraud Transactions

```python
df["Fraud_Flag"] == "YES"
```

Finds fraud rows.

Example:

```text
214 frauds
```

---

## Safe Transactions

```python
Fraud_Flag == "NO"
```

Normal transactions.

Example:

```text
786 safe
```

---

## Fraud Rate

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

## Average Risk Score

```python
df["Risk_Score"].mean()
```

Average fraud risk.

Example:

```text
47.2
```

---

# 12. KPI Cards

```python
st.columns(5)
```

Creates:

```text
5 boxes side by side
```

Example:

```text
Total
Fraud
Safe
Rate
Risk
```

---

## Metric Cards

```python
st.metric()
```

Shows fancy number card.

Example:

```text
Fraud Transactions
214
```

Looks professional.

---

# 13. Divider

```python
st.divider()
```

Adds horizontal line.

Makes UI cleaner.

---

# 14. Latest Transactions

```python
df.tail(10)
```

Shows:

```text
Last 10 rows
```

Useful for recent transactions.

---

## Data Table

```python
st.dataframe()
```

Shows interactive table.

Can:

✅ scroll  
✅ search  
✅ resize

---

# 15. Fraud Transactions Table

Shows only:

```python
Fraud_Flag == "YES"
```

Purpose:

```text
See suspicious activity only
```

---

# 16. Risk Score Chart

```python
st.bar_chart()
```

Creates graph.

Shows:

```text
Risk distribution
```

High bars:

```text
More suspicious
```

---

# 17. Merchant Analysis

Checks:

```text
Amazon
ATM
Swiggy
Uber
```

Question:

```text
Where are transactions happening?
```

Useful for business analysis.

---

# 18. Location Analysis

Checks:

```text
Delhi
Mumbai
Kolkata
```

Question:

```text
Which location is riskier?
```

---

# 19. Fraud Reason Analysis

Shows top reasons.

Example:

```text
High amount
Night transaction
ATM usage
```

Helps bank understand:

```text
Why fraud happens
```

---

# 20. Download Button

```python
st.download_button()
```

Lets user download:

```text
fraud_report.csv
```

Why useful?

Business teams can:

```text
Download report
Share report
Analyze later
```

---

# 21. Final Workflow

```text
Open Dashboard
        ↓
Load CSV
        ↓
Show KPIs
        ↓
Show Fraud Table
        ↓
Show Charts
        ↓
Download Report
```

---

# 22. Interview Explanation

**Question:** What is app.py?

**Answer:**

> app.py is the visualization layer of my banking fraud detection system. It loads the processed fraud report and provides an interactive dashboard using Streamlit to monitor KPIs, fraud trends, merchant analysis, location analysis, and suspicious transactions.

---

# 23. Why Streamlit?

I chose Streamlit because:

✅ Python-only development  
✅ Fast dashboard creation  
✅ Easy deployment  
✅ Interactive charts  
✅ Good for analytics projects

---

# 24. One-Line Easy Explanation

> app.py converts fraud data into an easy-to-understand website dashboard.
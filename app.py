import streamlit as st
import pandas as pd

# ----------------------------------
# Page Configuration
# ----------------------------------
st.set_page_config(
    page_title="Banking Fraud Dashboard",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Banking Transaction Fraud Dashboard")
st.markdown(
    "Real-Time Fraud Analysis using Python + Pandas + Streamlit"
)

# ----------------------------------
# Load Data
# ----------------------------------
@st.cache_data
def load_data():

    try:
        df = pd.read_csv(
            "output/fraud_report.csv"
        )

        df["Transaction_Time"] = pd.to_datetime(
            df["Transaction_Time"]
        )

        return df

    except:
        return pd.DataFrame()


df = load_data()

# ----------------------------------
# No Data Case
# ----------------------------------
if df.empty:

    st.warning(
        "⚠️ Run main.py first to generate fraud report."
    )

# ----------------------------------
# Dashboard
# ----------------------------------
else:

    # KPIs
    total_transactions = len(df)

    fraud_transactions = len(
        df[df["Fraud_Flag"] == "YES"]
    )

    safe_transactions = len(
        df[df["Fraud_Flag"] == "NO"]
    )

    fraud_rate = round(
        (
            fraud_transactions
            /
            total_transactions
        ) * 100,
        2
    )

    avg_risk_score = round(
        df["Risk_Score"].mean(),
        2
    )

    # KPI Cards
    st.subheader("📌 Key Metrics")

    col1, col2, col3, col4, col5 = (
        st.columns(5)
    )

    col1.metric(
        "Total Transactions",
        total_transactions
    )

    col2.metric(
        "Fraud Transactions",
        fraud_transactions
    )

    col3.metric(
        "Safe Transactions",
        safe_transactions
    )

    col4.metric(
        "Fraud Rate %",
        fraud_rate
    )

    col5.metric(
        "Average Risk Score",
        avg_risk_score
    )

    st.divider()

    # ----------------------------------
    # Latest Transactions
    # ----------------------------------
    st.subheader(
        "⚡ Latest Transactions"
    )

    st.dataframe(
        df.tail(10),
        use_container_width=True
    )

    st.divider()

    # ----------------------------------
    # Fraud Transactions
    # ----------------------------------
    st.subheader(
        "🚨 Fraudulent Transactions"
    )

    fraud_df = df[
        df["Fraud_Flag"] == "YES"
    ]

    st.dataframe(
        fraud_df,
        use_container_width=True
    )

    st.divider()

    # ----------------------------------
    # Charts Section
    # ----------------------------------
    col1, col2 = st.columns(2)

    # Risk Score Distribution
    with col1:

        st.subheader(
            "📊 Risk Score Distribution"
        )

        st.bar_chart(
            df["Risk_Score"]
        )

    # Fraud by Merchant
    with col2:

        st.subheader(
            "🏪 Merchant Transactions"
        )

        merchant_counts = (
            df["Merchant"]
            .value_counts()
        )

        st.bar_chart(
            merchant_counts
        )

    st.divider()

    # ----------------------------------
    # Location Analysis
    # ----------------------------------
    col1, col2 = st.columns(2)

    with col1:

        st.subheader(
            "📍 Location Analysis"
        )

        location_counts = (
            df["Location"]
            .value_counts()
        )

        st.bar_chart(
            location_counts
        )

    with col2:

        st.subheader(
            "🚨 Fraud Reasons"
        )

        reason_counts = (
            fraud_df[
                "Fraud_Reason"
            ]
            .value_counts()
            .head(10)
        )

        st.bar_chart(
            reason_counts
        )

    st.divider()

    # ----------------------------------
    # Download Report
    # ----------------------------------
    st.subheader(
        "⬇️ Download Fraud Report"
    )

    csv = df.to_csv(
        index=False
    )

    st.download_button(
        label="Download CSV Report",
        data=csv,
        file_name="fraud_report.csv",
        mime="text/csv"
    )
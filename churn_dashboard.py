import streamlit as st
import sqlite3
import pandas as pd

# Connect to SQLite DB
conn = sqlite3.connect("churn.db", check_same_thread=False)
df = pd.read_sql("SELECT * FROM customers", conn)

# Streamlit setup
st.set_page_config(page_title="Customer Churn Dashboard", layout="wide")
st.title("📉 Customer Churn Dashboard")

# Sidebar Filters
st.sidebar.header("🔍 Filters")

contract = st.sidebar.multiselect(
    "Contract Type", options=df["contract"].unique(), default=df["contract"].unique()
)

internet = st.sidebar.multiselect(
    "Internet Service", options=df["internetservice"].unique(), default=df["internetservice"].unique()
)

# Filter data
filtered_df = df[
    (df["contract"].isin(contract)) & 
    (df["internetservice"].isin(internet))
]

# Summary KPIs
st.markdown("## 📊 Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", len(filtered_df))
col2.metric("Churned", filtered_df["churn_flag"].sum())
col3.metric("Churn Rate", f"{(filtered_df['churn_flag'].mean() * 100):.2f}%")

# Churn by Tenure Group
st.markdown("## ⏳ Churn Rate by Tenure Group")
churn_by_tenure = (
    filtered_df.groupby("tenure_group")["churn_flag"]
    .mean()
    .sort_index()
    .reset_index()
)
st.bar_chart(churn_by_tenure.set_index("tenure_group"))

# Churn by Internet Service
st.markdown("## 🌐 Churn Rate by Internet Service")
churn_by_internet = (
    filtered_df.groupby("internetservice")["churn_flag"]
    .mean()
    .sort_values(ascending=False)
    .reset_index()
)
st.bar_chart(churn_by_internet.set_index("internetservice"))

# Raw Data
st.markdown("## 🔍 Preview Filtered Data")
st.dataframe(filtered_df)

conn.close()

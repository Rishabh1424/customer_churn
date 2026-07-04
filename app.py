import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(page_title="Customer Churn Dashboard", layout="wide")

# Dashboard Title
st.title("📊 Customer Churn Analysis Dashboard")

# Load Dataset
df = pd.read_csv("customer_churn.csv")

# Show Dataset
st.subheader("Customer Dataset")
st.dataframe(df)

# KPIs
total_customers = len(df)
churn_customers = len(df[df["Churn"] == "Yes"])
active_customers = len(df[df["Churn"] == "No"])
churn_rate = (churn_customers / total_customers) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", total_customers)
col2.metric("Churn Customers", churn_customers)
col3.metric("Active Customers", active_customers)
col4.metric("Churn Rate", f"{churn_rate:.2f}%")

# Churn Distribution
st.subheader("Churn Distribution")
st.bar_chart(df["Churn"].value_counts())

# Contract Type
st.subheader("Customers by Contract Type")
st.bar_chart(df["Contract"].value_counts())

# Internet Service
st.subheader("Internet Service")
st.bar_chart(df["InternetService"].value_counts())

# Monthly Charges
st.subheader("Monthly Charges")
st.line_chart(df["MonthlyCharges"])

# Dataset Summary
st.subheader("Dataset Summary")
st.write(df.describe())

# Footer
st.success("Customer Churn Dashboard Created Successfully!")
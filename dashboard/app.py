import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="RetailPulse Dashboard", layout="wide")

st.title("🛒 RetailPulse Dashboard")
st.write("AI-Powered Customer Analytics & Demand Forecasting Platform")

# Load Data
df = pd.read_csv("data/Copy of online_retail_II.csv")

# Data Cleaning
df = df.dropna(subset=['Customer ID'])
df = df[df['Quantity'] > 0]
df = df.drop_duplicates()

df['TotalPrice'] = df['Quantity'] * df['Price']
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# KPIs
st.subheader("📊 Business Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Transactions", len(df))
col2.metric("Customers", df['Customer ID'].nunique())
col3.metric("Products", df['StockCode'].nunique())

# Dataset Preview
st.subheader("📄 Dataset Preview")
st.dataframe(df.head())

# Top Products
st.subheader("🏆 Top Selling Products")

top_products = (
    df.groupby('Description')['Quantity']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))
top_products.plot(kind='bar', ax=ax)

st.pyplot(fig)

# Monthly Sales Trend
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    df.groupby(df['InvoiceDate'].dt.to_period('M'))
    ['TotalPrice']
    .sum()
)

fig2, ax2 = plt.subplots(figsize=(10,5))
monthly_sales.plot(ax=ax2)

st.pyplot(fig2)
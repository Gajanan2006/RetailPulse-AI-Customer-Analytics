# RetailPulse – AI-Powered Customer Analytics & Demand Forecasting


import streamlit as st
import pandas as pd
import numpy as np
import os

# Page configuration
st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 RetailPulse")
st.subheader("AI-Powered Customer Analytics & Demand Forecasting Platform")

st.markdown("---")

# Dataset paths
DATA_PATH = "data"

def load_data(filename):
    path = os.path.join(DATA_PATH, filename)

    if os.path.exists(path):
        return pd.read_csv(path)

    return None


# Load datasets
sales_df = load_data("sales_data.csv")
rfm_df = load_data("rfm_clusters.csv")
inventory_df = load_data("inventory_optimization_results.csv")
forecast_df = load_data("forecast_data.csv")


# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Overview",
        "Sales Analytics",
        "Customer Segmentation",
        "Demand Forecasting",
        "Churn Prediction",
        "Inventory Optimization"
    ]
)


# Overview
if page == "Overview":

    st.header("Business Overview")

    if sales_df is not None:

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Revenue",
            f"₹{sales_df['Revenue'].sum():,.0f}"
        )

        col2.metric(
            "Total Units Sold",
            f"{sales_df['Units_Sold'].sum():,.0f}"
        )

        col3.metric(
            "Total Stores",
            sales_df["Store_ID"].nunique()
        )

        col4.metric(
            "Total Products",
            sales_df["Product_ID"].nunique()
        )

        st.subheader("Sales Dataset Preview")
        st.dataframe(sales_df.head(10), use_container_width=True)

    else:
        st.warning("Sales dataset not found.")


# Sales Analytics
elif page == "Sales Analytics":

    st.header("Sales Analytics")

    if sales_df is not None:

        st.metric(
            "Total Revenue",
            f"₹{sales_df['Revenue'].sum():,.2f}"
        )

        st.subheader("Revenue by Category")

        revenue_category = sales_df.groupby(
            "Category"
        )["Revenue"].sum()

        st.bar_chart(revenue_category)

        st.subheader("Units Sold by Region")

        region_sales = sales_df.groupby(
            "Region"
        )["Units_Sold"].sum()

        st.bar_chart(region_sales)

        st.subheader("Sales Data")
        st.dataframe(sales_df, use_container_width=True)

    else:
        st.warning("Sales dataset not found.")


# Customer Segmentation
elif page == "Customer Segmentation":

    st.header("Customer Segmentation")

    if rfm_df is not None:

        st.metric(
            "Total Customers",
            len(rfm_df)
        )

        if "Cluster" in rfm_df.columns:

            st.subheader("Customer Distribution")

            st.bar_chart(
                rfm_df["Cluster"].value_counts().sort_index()
            )

            st.subheader("Customer Segment Details")

            st.dataframe(
                rfm_df,
                use_container_width=True
            )

        else:
            st.warning("Cluster column not found.")

    else:
        st.warning("RFM dataset not found.")


# Demand Forecasting
elif page == "Demand Forecasting":

    st.header("Demand Forecasting")

    if forecast_df is not None:

        st.subheader("Forecast Dataset")

        st.dataframe(
            forecast_df.head(100),
            use_container_width=True
        )

        numeric_columns = forecast_df.select_dtypes(
            include=np.number
        ).columns.tolist()

        if numeric_columns:

            selected_column = st.selectbox(
                "Select Forecast Metric",
                numeric_columns
            )

            st.line_chart(forecast_df[selected_column])

    else:
        st.warning("Forecast dataset not found.")


# Churn Prediction
elif page == "Churn Prediction":

    st.header("Customer Churn Analysis")

    churn_model_path = "models/churn_model.pkl"

    if os.path.exists(churn_model_path):

        import joblib

        model = joblib.load(churn_model_path)

        st.success("Churn model loaded successfully.")

        st.subheader("Predict Customer Inactivity")

        frequency = st.number_input(
            "Customer Purchase Frequency",
            min_value=0.0,
            value=5.0
        )

        monetary = st.number_input(
            "Customer Monetary Value",
            min_value=0.0,
            value=1500.0
        )

        if st.button("Predict Customer Status"):

            input_data = pd.DataFrame({
                "Frequency": [frequency],
                "Monetary": [monetary]
            })

            prediction = model.predict(input_data)[0]

            if prediction == 1:
                st.error("Customer predicted as Inactive.")
            else:
                st.success("Customer predicted as Active.")

    else:
        st.warning(
            "Churn model not found. Run 05_churn_prediction.ipynb first."
        )


# Inventory Optimization
elif page == "Inventory Optimization":

    st.header("Inventory Optimization")

    if inventory_df is not None:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Store-Product Records",
            len(inventory_df)
        )

        col2.metric(
            "Reorder Required",
            int(
                (inventory_df["Inventory_Status"] == "Reorder Required").sum()
            )
        )

        col3.metric(
            "Total Reorder Quantity",
            int(inventory_df["Final_Reorder_Quantity"].sum())
        )

        st.subheader("Inventory Status")

        st.bar_chart(
            inventory_df["Inventory_Status"].value_counts()
        )

        st.subheader("Inventory Recommendations")

        st.dataframe(
            inventory_df,
            use_container_width=True
        )

    else:
        st.warning(
            "Inventory results not found. Run 06_inventory_optimization.ipynb first."
        )


st.markdown("---")

st.caption("RetailPulse | AI-Powered Retail Intelligence Platform")
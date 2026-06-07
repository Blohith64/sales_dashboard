import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Sales KPI Dashboard", layout="wide")

# Sample Sales Data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Sales": [50000, 60000, 55000, 70000, 65000, 80000,
              75000, 90000, 85000, 95000, 100000, 120000],
    "Orders": [120, 140, 130, 160, 150, 180,
               170, 200, 190, 220, 240, 280]
}

df = pd.DataFrame(data)

# KPI Calculations
total_sales = df["Sales"].sum()
total_orders = df["Orders"].sum()
avg_sales = df["Sales"].mean()
best_month = df.loc[df["Sales"].idxmax(), "Month"]

# Title
st.title("📊 Sales KPI Dashboard")

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,}")
col2.metric("Total Orders", f"{total_orders:,}")
col3.metric("Average Monthly Sales", f"₹{avg_sales:,.0f}")
col4.metric("Best Month", best_month)

st.markdown("---")

# Sales Trend Chart
st.subheader("Monthly Sales Trend")
fig_sales = px.line(
    df,
    x="Month",
    y="Sales",
    markers=True,
    title="Sales Performance by Month"
)
st.plotly_chart(fig_sales, use_container_width=True)

# Orders Chart
st.subheader("Monthly Orders")
fig_orders = px.bar(
    df,
    x="Month",
    y="Orders",
    title="Orders by Month"
)
st.plotly_chart(fig_orders, use_container_width=True)

# Data Table
st.subheader("Sales Data")
st.dataframe(df, use_container_width=True)
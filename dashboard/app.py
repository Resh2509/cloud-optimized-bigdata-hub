from pathlib import Path
import sys

import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from dashboard.database import run_query
from dashboard.queries import (
    REVENUE_QUERY,
    PRODUCT_QUERY,
    CUSTOMER_QUERY,
    SELLER_QUERY,
    DELIVERY_QUERY,
)

st.set_page_config(
    page_title="Cloud Optimized Big Data Hub",
    page_icon="☁️",
    layout="wide"
)

st.title("☁️ Cloud Optimized Big Data Hub")

st.markdown("---")

# Load Data

revenue = run_query(REVENUE_QUERY)
products = run_query(PRODUCT_QUERY)
customers = run_query(CUSTOMER_QUERY)
sellers = run_query(SELLER_QUERY)
delivery = run_query(DELIVERY_QUERY)

# ---------------- KPI ----------------

total_revenue = revenue["revenue"].sum()
total_orders = revenue["total_orders"].sum()
avg_order = revenue["avg_order_value"].mean()

late_orders = int(delivery["late_orders"][0])

c1, c2, c3, c4 = st.columns(4)

c1.metric("Revenue", f"${total_revenue:,.2f}")

c2.metric("Orders", f"{int(total_orders):,}")

c3.metric("Average Order", f"${avg_order:.2f}")

c4.metric("Late Deliveries", late_orders)

st.markdown("---")

# Revenue Trend

st.subheader("Revenue Trend")

revenue["month"] = (
    revenue["purchase_year"].astype(str)
    + "-"
    + revenue["purchase_month"].astype(str)
)

fig = px.line(
    revenue,
    x="month",
    y="revenue",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig, use_container_width=True)

# Product Revenue

st.subheader("Revenue by Product Category")

fig = px.bar(
    products.head(15),
    x="category",
    y="revenue",
    title="Top Categories"
)

st.plotly_chart(fig, use_container_width=True)

# Customer Revenue

left, right = st.columns(2)

with left:

    st.subheader("Top Customers")

    fig = px.bar(
        customers.head(10),
        x="customer_id",
        y="revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

with right:

    st.subheader("Top Sellers")

    fig = px.bar(
        sellers.head(10),
        x="seller_id",
        y="revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

# Delivery

st.subheader("Delivery Performance")

st.dataframe(delivery)

# Download Revenue

csv = revenue.to_csv(index=False)

st.download_button(
    "Download Revenue Report",
    csv,
    "revenue.csv",
    "text/csv"
)
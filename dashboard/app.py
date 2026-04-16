import sys

import streamlit as st
import pandas as pd

import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)
from db.config import engine

st.set_page_config(page_title="Mini Data Pipeline Dashboard", layout="wide")

st.title("📊 Product Analytics Dashboard")

# ----------------------------
# LOAD DATA FROM DATABASE
# ----------------------------
@st.cache_data
def load_data():
    products = pd.read_sql("SELECT * FROM products", engine)
    ratings = pd.read_sql("SELECT * FROM ratings", engine)
    return products, ratings


products, ratings = load_data()

# ----------------------------
# SIDEBAR FILTERS
# ----------------------------
categories = products["category"].unique()
selected_category = st.sidebar.selectbox("Select Category", categories)

filtered_products = products[products["category"] == selected_category]

# ----------------------------
# METRICS
# ----------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Products", len(products))
col2.metric("Avg Price", round(products["price"].mean(), 2))
col3.metric("Selected Category Items", len(filtered_products))

# ----------------------------
# PRODUCT TABLE
# ----------------------------
st.subheader("📦 Products")
st.dataframe(filtered_products)

# ----------------------------
# JOIN DATA (PRODUCT + RATINGS)
# ----------------------------
merged = pd.merge(products, ratings, left_on="id", right_on="product_id")

st.subheader("⭐ Ratings Overview")
st.dataframe(merged[["title", "price", "category", "rate", "count"]])

# ----------------------------
# SIMPLE ANALYTICS
# ----------------------------
st.subheader("📈 Category Breakdown")
category_counts = products["category"].value_counts()
st.bar_chart(category_counts)

st.subheader("💰 Price Distribution")
st.bar_chart(products["price"])
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from src.analysis import clean_orders, calculate_kpis
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "orders.csv"
st.set_page_config(page_title="E-Commerce Sales Analytics", page_icon="📊", layout="wide")
st.title("E-Commerce Sales Analytics")
st.caption("Business intelligence dashboard built with simulated order data.")
if not DATA.exists():
    st.info("Dataset missing. Run `python src/generate_data.py` first.")
    st.stop()
df = clean_orders(pd.read_csv(DATA))
with st.sidebar:
    st.header("Filters")
    regions = st.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
    categories = st.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
    min_date, max_date = df.order_date.min().date(), df.order_date.max().date()
    dates = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
filtered = df[df.region.isin(regions) & df.category.isin(categories)]
if isinstance(dates, tuple) and len(dates) == 2:
    filtered = filtered[filtered.order_date.between(pd.Timestamp(dates[0]), pd.Timestamp(dates[1]) + pd.Timedelta(days=1))]
k = calculate_kpis(filtered)
a,b,c,d = st.columns(4)
a.metric("Revenue", f"₹{k['revenue']:,.0f}")
b.metric("Profit", f"₹{k['profit']:,.0f}")
c.metric("Orders", f"{k['orders']:,}")
d.metric("Average order value", f"₹{k['average_order_value']:,.0f}")
st.metric("Profit margin", f"{k['profit_margin']:.1%}")
if filtered.empty:
    st.warning("No orders match these filters.")
    st.stop()
monthly = filtered.groupby("month", as_index=False).agg(revenue=("revenue", "sum"), profit=("profit", "sum"))
category = filtered.groupby("category", as_index=False).agg(revenue=("revenue", "sum"))
region = filtered.groupby("region", as_index=False).agg(revenue=("revenue", "sum"))
left,right = st.columns(2)
left.plotly_chart(px.line(monthly, x="month", y=["revenue", "profit"], markers=True, title="Monthly revenue and profit"), use_container_width=True)
right.plotly_chart(px.bar(category, x="category", y="revenue", title="Revenue by category"), use_container_width=True)
left,right = st.columns(2)
left.plotly_chart(px.bar(region, x="region", y="revenue", title="Revenue by region"), use_container_width=True)
top = filtered.groupby("product", as_index=False).agg(units=("quantity", "sum"), revenue=("revenue", "sum")).sort_values("revenue", ascending=False).head(10)
right.plotly_chart(px.bar(top, x="revenue", y="product", orientation="h", title="Top 10 products"), use_container_width=True)
st.subheader("Filtered orders")
st.dataframe(filtered.sort_values("order_date", ascending=False), use_container_width=True)
st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"), "filtered_orders.csv", "text/csv")

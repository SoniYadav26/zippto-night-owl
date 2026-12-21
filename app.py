import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("Zippto Night Owl — Unit Economics & Experiment Dashboard")

df = pd.read_csv("outputs/orders_launch_econ.csv")
exp = pd.read_csv("experiment_assignment.csv")
exp["group_clean"] = exp["experiment_group"].astype(str).str.strip().str.lower().str.replace(" ", "_")
df = df.merge(exp[["customer_id", "group_clean"]], on="customer_id", how="left")

df["hour_band"] = df["is_night"].map({True: "Night (00-04 IST)", False: "Day (04-24 IST)"})
df["on_time"] = df["delivered_minutes"] <= df["promised_minutes"]

# Sidebar Filters
st.sidebar.header("Filters")
cities = st.sidebar.multiselect("City", sorted(df["city_clean"].unique()), default=sorted(df["city_clean"].unique()))
bands = st.sidebar.multiselect("Hour Band", sorted(df["hour_band"].unique()), default=sorted(df["hour_band"].unique()))
weeks = st.sidebar.multiselect("Week Since Launch", sorted(df["week_since_launch"].unique()), default=sorted(df["week_since_launch"].unique()))
groups = st.sidebar.multiselect("Experiment Group", sorted(df["group_clean"].dropna().unique()), default=sorted(df["group_clean"].dropna().unique()))

f = df[
    df["city_clean"].isin(cities)
    & df["hour_band"].isin(bands)
    & df["week_since_launch"].isin(weeks)
    & df["group_clean"].isin(groups)
].copy()

# KPIs
orders_n = f["order_id"].nunique()
gmv_total = f["gmv"].sum()
aov = f["gmv"].mean() if len(f) else 0
cm_avg = f["contribution_margin"].mean() if len(f) else 0
on_time_pct = (f["on_time"].mean() * 100) if len(f) else 0

cust_orders = f.groupby("customer_id")["order_id"].nunique()
repeat_pct = ((cust_orders >= 2).mean() * 100) if len(cust_orders) else 0

c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Orders", f"{orders_n:,}")
c2.metric("GMV", f"₹{gmv_total:,.0f}")
c3.metric("AOV", f"₹{aov:,.2f}")
c4.metric("CM / Order", f"₹{cm_avg:,.2f}")
c5.metric("On-time %", f"{on_time_pct:.1f}%")
c6.metric("Repeat %", f"{repeat_pct:.1f}%")

st.subheader("Contribution Margin by City & Hour Band")
city_tbl = f.groupby(["city_clean", "hour_band"]).agg(
    orders=("order_id", "nunique"),
    avg_gmv=("gmv", "mean"),
    avg_cm=("contribution_margin", "mean"),
    on_time_pct=("on_time", lambda s: s.mean() * 100),
).reset_index()
st.dataframe(city_tbl, use_container_width=True)

st.subheader("Weekly Orders Trend")
weekly = f.groupby(["week_since_launch", "hour_band"])["order_id"].nunique().unstack(fill_value=0)
st.line_chart(weekly)

st.subheader("Contribution Margin by Hour Band")
st.bar_chart(f.groupby("hour_band")["contribution_margin"].mean())
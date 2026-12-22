from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("Zippto Night Owl — Unit Economics & Experiment Dashboard")

econ_path = Path("outputs/orders_launch_econ.csv")
exp_path = Path("experiment_assignment.csv")
weekly_path = Path("outputs/m4_weekly_experiment.csv")
answers_path = Path("outputs/m3_answers_table.csv")
audit_path = Path("outputs/m1_audit.csv")

if econ_path.exists() and exp_path.exists():
    df = pd.read_csv(econ_path)
    exp = pd.read_csv(exp_path)
    exp["group_clean"] = (
        exp["experiment_group"].astype(str).str.strip().str.lower().str.replace(" ", "_")
    )
    df = df.merge(exp[["customer_id", "group_clean"]], on="customer_id", how="left")
    df["hour_band"] = df["is_night"].map({True: "Night (00-04 IST)", False: "Day (04-24 IST)"})
    df["on_time"] = df["delivered_minutes"] <= df["promised_minutes"]

    st.sidebar.header("Filters")
    cities = st.sidebar.multiselect(
        "City", sorted(df["city_clean"].dropna().unique()), default=sorted(df["city_clean"].dropna().unique())
    )
    bands = st.sidebar.multiselect(
        "Hour Band", sorted(df["hour_band"].dropna().unique()), default=sorted(df["hour_band"].dropna().unique())
    )
    weeks = st.sidebar.multiselect(
        "Week Since Launch",
        sorted(df["week_since_launch"].dropna().unique()),
        default=sorted(df["week_since_launch"].dropna().unique()),
    )
    groups = st.sidebar.multiselect(
        "Experiment Group",
        sorted(df["group_clean"].dropna().unique()),
        default=sorted(df["group_clean"].dropna().unique()),
    )

    f = df[
        df["city_clean"].isin(cities)
        & df["hour_band"].isin(bands)
        & df["week_since_launch"].isin(weeks)
        & df["group_clean"].isin(groups)
    ].copy()

    orders_n = f["order_id"].nunique()
    gmv_total = f["gmv"].sum()
    aov = f["gmv"].mean() if len(f) else 0.0
    cm_avg = f["contribution_margin"].mean() if len(f) else 0.0
    on_time_pct = (f["on_time"].mean() * 100) if len(f) else 0.0
    cust_orders = f.groupby("customer_id")["order_id"].nunique()
    repeat_pct = ((cust_orders >= 2).mean() * 100) if len(cust_orders) else 0.0

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("Orders", f"{orders_n:,}")
    c2.metric("GMV", f"₹{gmv_total:,.0f}")
    c3.metric("AOV", f"₹{aov:,.2f}")
    c4.metric("CM / Order", f"₹{cm_avg:,.2f}")
    c5.metric("On-time %", f"{on_time_pct:.1f}%")
    c6.metric("Repeat %", f"{repeat_pct:.1f}%")

    st.subheader("Contribution Margin by City & Hour Band")
    city_tbl = (
        f.groupby(["city_clean", "hour_band"])
        .agg(
            orders=("order_id", "nunique"),
            avg_gmv=("gmv", "mean"),
            avg_cm=("contribution_margin", "mean"),
            on_time_pct=("on_time", lambda s: s.mean() * 100),
        )
        .reset_index()
    )
    st.dataframe(city_tbl, use_container_width=True)

    st.subheader("Weekly Orders Trend")
    weekly = f.groupby(["week_since_launch", "hour_band"])["order_id"].nunique().unstack(fill_value=0)
    st.line_chart(weekly)

    st.subheader("Contribution Margin by Hour Band")
    st.bar_chart(f.groupby("hour_band")["contribution_margin"].mean())

else:
    st.info(
        "Running in Cloud lightweight mode (raw order-level CSVs are gitignored). "
        "Showing verified cohort metrics, weekly experiment exports, and city night CM."
    )

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Delivered (16w)", "319,394")
    c2.metric("Since-Launch Delivered", "175,041")
    c3.metric("Day CM / Order", "₹97.19")
    c4.metric("Night CM / Order", "−₹20.99")
    c5.metric("Freq Lift (p=1.66e-10)", "+0.0966")

    night_city_df = pd.DataFrame(
        {
            "city": ["Hyderabad", "Gurugram", "Mumbai", "Bengaluru"],
            "night_orders": [5061, 5239, 8973, 10070],
            "avg_gmv": [478.24, 471.60, 472.89, 477.31],
            "avg_night_cm": [-51.38, -49.70, -9.03, -1.40],
        }
    )
    st.subheader("Night Contribution Margin by City")
    st.bar_chart(night_city_df.set_index("city")["avg_night_cm"])
    st.dataframe(night_city_df, use_container_width=True)

    if weekly_path.exists():
        weekly_exp = pd.read_csv(weekly_path)
        st.subheader("Weekly Night Experiment — Orders & CM")
        st.dataframe(weekly_exp, use_container_width=True)
        pivot_cm = weekly_exp.pivot(index="week_since_launch", columns="group_clean", values="avg_cm")
        st.line_chart(pivot_cm)

    if answers_path.exists():
        st.subheader("12 Business Questions Summary")
        st.dataframe(pd.read_csv(answers_path), use_container_width=True)

    if audit_path.exists():
        st.subheader("Data Quality Audit Log")
        st.dataframe(pd.read_csv(audit_path), use_container_width=True)
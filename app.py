import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("Data/dashboard_agg.csv")
    df["net_gmv"] = df["gmv"] - df["refund_amt"]
    df["net_contrib"] = df["contrib_before_store"] - df["night_store_cost"]
    return df

df = load_data()

st.title("Zippto Night Owl — Executive Dashboard (M5)")
st.caption("Post-Launch Performance: 28 Sep – 22 Nov 2026 (IST) | Interactive Unit Economics & Experiment Readout")

# --- SIDEBAR FILTERS (M5 REQUIRED) ---
st.sidebar.header("Filters")
cities = st.sidebar.multiselect("City", sorted(df["city"].unique()), default=sorted(df["city"].unique()))
bands = st.sidebar.multiselect("Hour Band", sorted(df["hour_band"].unique()), default=sorted(df["hour_band"].unique()))
weeks = st.sidebar.multiselect("Week", sorted(df["week"].unique()), default=sorted(df["week"].unique()))
groups = st.sidebar.multiselect("Experiment Group", sorted(df["experiment_group"].unique()), default=sorted(df["experiment_group"].unique()))

filtered = df[
    (df["city"].isin(cities)) &
    (df["hour_band"].isin(bands)) &
    (df["week"].isin(weeks)) &
    (df["experiment_group"].isin(groups))
]

if filtered.empty:
    st.warning("No data matches the selected filters. Adjust your sidebar selections.")
    st.stop()

# --- KPI ROW (M5 REQUIRED: Orders, GMV, AOV, Margin/Order, Repeat Rate, On-Time %) ---
total_orders = int(filtered["orders"].sum())
total_gmv = filtered["gmv"].sum()
aov = total_gmv / total_orders if total_orders else 0
margin_per_order = filtered["net_contrib"].sum() / total_orders if total_orders else 0
repeat_rate = (filtered["repeat_orders"].sum() / total_orders * 100) if total_orders else 0
on_time_pct = (filtered["on_time_orders"].sum() / total_orders * 100) if total_orders else 0

c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Orders", f"{total_orders:,}")
c2.metric("GMV", f"₹{total_gmv/1e6:.2f}M")
c3.metric("AOV", f"₹{aov:,.2f}")
c4.metric("Margin / Order", f"₹{margin_per_order:,.2f}")
c5.metric("Repeat Order %", f"{repeat_rate:.2f}%")
c6.metric("On-Time %", f"{on_time_pct:.2f}%")

st.divider()

# --- DRILL-DOWN 1: CITY -> STORE ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("City → Store Drill-Down")
    drill_city = st.selectbox("Select City to Drill into Stores (or All)", ["All Cities"] + sorted(filtered["city"].unique()))
    if drill_city == "All Cities":
        grp_col = "city"
        geo_df = filtered.groupby("city", as_index=False).agg(
            orders=("orders", "sum"),
            net_contrib=("net_contrib", "sum"),
            gmv=("gmv", "sum")
        )
        title_geo = "Contribution Margin per Order by City"
    else:
        grp_col = "store_id"
        geo_df = filtered[filtered["city"] == drill_city].groupby("store_id", as_index=False).agg(
            orders=("orders", "sum"),
            net_contrib=("net_contrib", "sum"),
            gmv=("gmv", "sum")
        )
        title_geo = f"Contribution Margin per Order by Store ({drill_city})"

    geo_df["margin_per_order"] = geo_df["net_contrib"] / geo_df["orders"]
    fig_geo = px.bar(
        geo_df.sort_values("margin_per_order"),
        x=grp_col,
        y="margin_per_order",
        color="margin_per_order",
        color_continuous_scale=["#E33A3A", "#F5F5F5", "#4DC940"],
        color_continuous_midpoint=0,
        title=title_geo,
        labels={"margin_per_order": "Margin / Order (₹)"}
    )
    st.plotly_chart(fig_geo, use_container_width=True)

# --- DRILL-DOWN 2: WEEK -> DAY ---
with col_right:
    st.subheader("Week → Day Drill-Down")
    drill_week = st.selectbox("Select Week to Drill into Days (or All)", ["All Weeks"] + sorted(filtered["week"].unique()))
    if drill_week == "All Weeks":
        t_col = "week"
        time_df = filtered.groupby(["week", "experiment_group"], as_index=False).agg(orders=("orders", "sum"))
        title_time = "Weekly Orders by Experiment Group"
    else:
        t_col = "day"
        time_df = filtered[filtered["week"] == drill_week].groupby(["day", "experiment_group"], as_index=False).agg(orders=("orders", "sum"))
        title_time = f"Daily Orders by Experiment Group ({drill_week})"

    fig_time = px.line(
        time_df.sort_values(t_col),
        x=t_col,
        y="orders",
        color="experiment_group",
        markers=True,
        title=title_time,
        labels={"orders": "Delivered Orders", "experiment_group": "Group"}
    )
    st.plotly_chart(fig_time, use_container_width=True)

st.divider()

# --- SUMMARY TABLE ---
st.subheader("Breakdown by City & Hour Band")
summary_tbl = (
    filtered.groupby(["city", "hour_band"], as_index=False)
    .agg(
        orders=("orders", "sum"),
        gmv=("gmv", "sum"),
        net_contrib=("net_contrib", "sum"),
        on_time_orders=("on_time_orders", "sum"),
        repeat_orders=("repeat_orders", "sum"),
    )
)
summary_tbl["AOV (₹)"] = (summary_tbl["gmv"] / summary_tbl["orders"]).round(2)
summary_tbl["Margin / Order (₹)"] = (summary_tbl["net_contrib"] / summary_tbl["orders"]).round(2)
summary_tbl["On-Time %"] = (summary_tbl["on_time_orders"] / summary_tbl["orders"] * 100).round(2)
summary_tbl["Repeat Order %"] = (summary_tbl["repeat_orders"] / summary_tbl["orders"] * 100).round(2)

st.dataframe(
    summary_tbl[["city", "hour_band", "orders", "gmv", "AOV (₹)", "Margin / Order (₹)", "On-Time %", "Repeat Order %"]],
    use_container_width=True,
    hide_index=True
)

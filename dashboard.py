import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Uber Rapido Data Platform", layout="wide")

st.title("🚖 Uber–Rapido Data Engineering & Analytics Platform")

# ---------------- LOAD PIPELINE DATA ---------------- #

@st.cache_data
def load_pipeline():

    import python_block
    import transform
    import load

    raw_df = python_block.rides_df
    transformed_df = transform.transformed_rides
    clean_df = load.clean_rides

    return raw_df, transformed_df, clean_df


raw_df, transformed_df, df = load_pipeline()

df["ride_start_time"] = pd.to_datetime(df["ride_start_time"])
df["month"] = df["ride_start_time"].dt.to_period("M").astype(str)

# ---------------- SIDEBAR FILTERS ---------------- #

st.sidebar.header("🔎 Dashboard Filters")

platform_filter = st.sidebar.multiselect(
    "Platform",
    df["platform"].unique(),
    default=df["platform"].unique()
)

city_filter = st.sidebar.multiselect(
    "City",
    df["city"].unique(),
    default=df["city"].unique()
)

category_filter = st.sidebar.multiselect(
    "Ride Category",
    df["ride_category"].unique(),
    default=df["ride_category"].unique()
)

df = df[
    (df["platform"].isin(platform_filter)) &
    (df["city"].isin(city_filter)) &
    (df["ride_category"].isin(category_filter))
]

completed = df[df["ride_status"] == "completed"]

st.divider()

# ---------------- ETL PIPELINE SECTION ---------------- #

st.header("⚙️ ETL Pipeline Monitoring")

c1, c2, c3 = st.columns(3)

c1.metric("Extract Rows", f"{len(raw_df):,}")
c2.metric("Transform Rows", f"{len(transformed_df):,}")
c3.metric("Load Rows", f"{len(df):,}")

c4, c5, c6 = st.columns(3)

c4.metric("Columns", df.shape[1])
c5.metric("Unique Drivers", df["driver_id"].nunique())
c6.metric("Cities", df["city"].nunique())

st.divider()

# ---------------- DATA QUALITY ---------------- #

st.header("🧹 Data Quality Monitoring")

null_values = df.isnull().sum().sum()
duplicates = df.duplicated().sum()

if "has_anomaly" in df.columns:
    anomalies = df["has_anomaly"].sum()
else:
    anomalies = 0

q1, q2, q3 = st.columns(3)

q1.metric("Null Values", null_values)
q2.metric("Duplicate Rows", duplicates)
q3.metric("Anomaly Rows", anomalies)

st.divider()

# ---------------- KPI METRICS ---------------- #

st.header("📊 Business KPIs")

total_rides = len(df)
revenue = completed["fare_amount"].sum()
avg_fare = completed["fare_amount"].mean()

surge_rate = df["is_surge"].mean()*100
cancel_rate = (df["ride_status"] == "cancelled").mean()*100

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Total Rides", f"{total_rides:,}")
k2.metric("Revenue", f"₹{revenue:,.0f}")
k3.metric("Avg Fare", f"₹{avg_fare:.2f}")
k4.metric("Surge Rate", f"{surge_rate:.1f}%")
k5.metric("Cancellation Rate", f"{cancel_rate:.1f}%")

st.divider()

# ---------------- REVENUE TREND ---------------- #

st.header("📈 Monthly Revenue Trend")

monthly = completed.groupby(["month", "platform"])["fare_amount"].sum().reset_index()

fig = px.line(
    monthly,
    x="month",
    y="fare_amount",
    color="platform",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- CITY ANALYTICS ---------------- #

st.header("🏙 Revenue by City")

city_rev = completed.groupby("city")["fare_amount"].sum().reset_index()

fig = px.bar(
    city_rev,
    x="city",
    y="fare_amount",
    color="city",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- PLATFORM DISTRIBUTION ---------------- #

st.header("🚖 Platform Distribution")

platform = df["platform"].value_counts().reset_index()
platform.columns = ["platform", "rides"]

fig = px.pie(
    platform,
    names="platform",
    values="rides",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- DEMAND HEATMAP ---------------- #

st.header("🔥 Ride Demand Heatmap")

df["hour"] = df["ride_start_time"].dt.hour
df["day"] = df["ride_start_time"].dt.day_name()

pivot = df.pivot_table(
    index="day",
    columns="hour",
    values="ride_id",
    aggfunc="count"
)

fig = px.imshow(
    pivot,
    color_continuous_scale="Turbo",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- DRIVER PERFORMANCE ---------------- #

st.header("🚘 Driver Performance")

driver = completed.groupby("driver_id").agg(
    rides=("ride_id", "count"),
    revenue=("fare_amount", "sum"),
    rating=("driver_rating", "mean")
).reset_index()

fig = px.scatter(
    driver,
    x="rides",
    y="revenue",
    size="rating",
    color="rating",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- CANCELLATION ANALYSIS ---------------- #

st.header("🚫 Cancellation Rate by City")

cancel = df.groupby("city")["ride_status"].apply(
    lambda x: (x == "cancelled").mean()*100
).reset_index(name="cancel_rate")

fig = px.bar(
    cancel,
    x="city",
    y="cancel_rate",
    color="cancel_rate",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)
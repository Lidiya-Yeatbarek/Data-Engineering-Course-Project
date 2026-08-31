import streamlit as st
import duckdb
import pandas as pd

st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Weather Dashboard")
st.write("Daily weather information")

# Connect to DuckDB
con = duckdb.connect(
    "/home/utentelidiya/Data-Engineering/Data-Engineering-Course-Project/warehouse/weather.duckdb",
    read_only=True
)
# Read cleaned dbt model
df = con.execute("""
    SELECT
        DATE,
        city,
        avg_temperature,
        max_temperature,
        min_temperature,
        precipitation
    FROM daily_weather
    ORDER BY DATE
""").fetchdf()

# Metrics
avg_temperature = df["avg_temperature"].mean()
max_temperature = df["max_temperature"].max()
min_temperature = df["min_temperature"].min()
total_precipitation = df["precipitation"].sum()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Average Temperature", f"{avg_temperature:.1f} °F")

with col2:
    st.metric("Maximum Temperature", f"{max_temperature:.1f} °F")

with col3:
    st.metric("Minimum Temperature", f"{min_temperature:.1f} °F")

with col4:
    st.metric("Total Precipitation", f"{total_precipitation:.2f}")

# Two dashboard charts
st.subheader("Weather Overview")

# Prepare city-level data
city_weather = (
    df.groupby("city", as_index=False)
      .agg(
          average_temperature=("avg_temperature", "mean"),
          total_precipitation=("precipitation", "sum")
      )
)

col1, col2 = st.columns(2)

# BAR CHART
with col1:
    st.subheader("🌡️ Average Temperature by City")

    st.bar_chart(
        city_weather.set_index("city")["average_temperature"]
    )

# CIRCLE / PIE CHART
with col2:
    st.subheader("🌧️ Precipitation by City")

    import plotly.express as px

    fig = px.pie(
        city_weather,
        names="city",
        values="total_precipitation",
        hole=0.35
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )
import sqlite3
import pandas as pd
import streamlit as st

st.title("Bengaluru Air Quality (Estimated)")

conn = sqlite3.connect("air_quality.db")
df = pd.read_sql("SELECT * FROM readings ORDER BY time", conn)
df["time"] = pd.to_datetime(df["time"])

st.metric("Average PM2.5 (μg/m³)", round(df["pm2_5"].mean(), 1))
st.caption("WHO 24-hour guideline: 15 μg/m³")

st.subheader("PM2.5 and PM10 over time")
st.line_chart(df.set_index("time")[["pm2_5", "pm10"]])

st.subheader("Raw data")
st.dataframe(df)

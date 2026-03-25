import pandas as pd
import streamlit as st

df = pd.read_csv("outputs/results.csv")

st.title("WMS Simulation Dashboard")

st.write("Order Fulfillment Results")
st.dataframe(df)

st.bar_chart(df['priority'].value_counts())
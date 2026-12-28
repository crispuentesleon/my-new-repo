import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Exploración de vehículos")
df = pd.DataFrame({"modelo": ["A", "B", "C"], "precio": [15000, 22000, 18000]})
st.dataframe(df)
fig = px.bar(df, x="modelo", y="precio", title="Precio por modelo")
st.plotly_chart(fig)

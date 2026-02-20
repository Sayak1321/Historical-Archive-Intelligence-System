import streamlit as st
import pandas as pd
import plotly.express as px

st.title("⏳ Timeline Explorer")

df = pd.DataFrame({
    "Event": [
        "Administrative Letter",
        "Revolt Newspaper",
        "Colonial Manuscript"
    ],
    "Year": [1872, 1857, 1901]
})

fig = px.scatter(
    df,
    x="Year",
    y="Event",
    title="Historical Documents Timeline"
)

st.plotly_chart(fig, use_container_width=True)
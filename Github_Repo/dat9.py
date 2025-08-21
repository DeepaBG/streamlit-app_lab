import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

st.title("Simple Streamlit Charts Demo")

# Sample data
data = pd.DataFrame(
    np.random.randn(20, 2),
    columns=["Sales", "Profit"]
)

# Line Chart
st.subheader("Line Chart")
st.line_chart(data)

# Bar Chart
st.subheader("Bar Chart")
st.bar_chart(data)

# Area Chart
st.subheader("Area Chart")
st.area_chart(data)

# Matplotlib Chart
st.subheader("Matplotlib Chart")
fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [10, 20, 25, 30])
st.pyplot(fig)

# Plotly Chart
st.subheader("Plotly Chart")
fig2 = px.scatter(data, x="Sales", y="Profit")
st.plotly_chart(fig2)

# Map Visualization
st.subheader("Map Visualization")
map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [12.9716, 77.5946],
    columns=["lat", "lon"]
)
st.map(map_data)

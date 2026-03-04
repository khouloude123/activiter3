import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit Data Dashboard")

st.write("This app generates random data and displays charts.")

rows = st.slider("Select number of rows", 10, 100, 50)

data = pd.DataFrame(
    np.random.randn(rows, 3),
    columns=["A", "B", "C"]
)

st.line_chart(data)
st.bar_chart(data)
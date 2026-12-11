import streamlit as st
import pandas as pd
import numpy as np


df = pd.DataFrame({
    "hours_of_study": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "exam_score": [50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
})


st.title("DataFrame Example")


st.dataframe(df)   # interactive table
st.table(df)       # static table


st.line_chart(df.set_index("hours_of_study"))  # line chart
st.bar_chart(df, x="hours_of_study", y="exam_score")  # bar chart


uploaded_file = st.file_uploader("Choose a file", type="csv")
if uploaded_file is not None:
    uploaded_df = pd.read_csv(uploaded_file)
    st.write("Uploaded DataFrame:")
    st.dataframe(uploaded_df)

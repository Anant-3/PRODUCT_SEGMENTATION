
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Product Segmentation",
    layout="wide"
)

st.title("AI Product Segmentation System")
st.write("ML and Deep Learning Based Project")

st.sidebar.header("Navigation")

page = st.sidebar.selectbox(
    "Select Page",
    ["Home", "Upload Dataset", "Analysis"]
)

if page == "Home":
    st.header("Welcome!")
    st.write("AI-powered product segmentation dashboard.")

elif page == "Upload Dataset":
    st.header("Upload Your Dataset")

    file = st.file_uploader(
        "Upload CSV file",
        type=["csv"]
    )

    if file is not None:
        df = pd.read_csv(file)
        st.success("Dataset uploaded successfully!")
        st.dataframe(df)

elif page == "Analysis":
    st.header("Data Analysis")
    st.write("Your analysis results will appear here.")

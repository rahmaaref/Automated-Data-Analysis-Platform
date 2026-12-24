import streamlit as st
import pandas as pd

from modules.cleaning.missing_detection import show_missing_detection
from modules.export import generate_report

def show_dashboard(df):

    st.header("Dashboard")

    st.subheader("Automatic Data Quality Report")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())
    col4.metric("Duplicate Rows", df.duplicated().sum())

    st.subheader("Column Quality Summary")

    summary = pd.DataFrame({
        "Data Type": df.dtypes.astype(str),
        "Non-Null Values": df.notnull().sum(),
        "Missing Values": df.isnull().sum(),
        "Missing (%)": (df.isnull().mean() * 100).round(2),
        "Unique Values": df.nunique()
    })

    st.dataframe(summary)

    show_missing_detection(df)
    
    st.download_button(
    label="Download Quality Report",
    data=generate_report(df, summary),
    file_name="data_quality_report.html",
    mime="text/html"
)
    st.subheader("Dataset Preview")
    st.dataframe(df.head())
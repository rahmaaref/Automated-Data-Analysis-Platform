import streamlit as st
import pandas as pd


def show_data_explorer(df):

    st.header("Data Explorer")

    # First and last rows
    st.subheader("First 5 Rows")
    st.dataframe(df.head())

    st.subheader("Last 5 Rows")
    st.dataframe(df.tail())

    # Column information
    st.subheader("Column Information")

    column_info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Non-Null Count": df.notnull().sum().values,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(column_info)

    # Numerical columns
    numerical_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # Categorical columns
    categorical_cols = df.select_dtypes(
        include=["object", "category", "string"]
    ).columns.tolist()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Numerical Columns")
        st.write(numerical_cols)

    with col2:
        st.subheader("Categorical Columns")
        st.write(categorical_cols)

    # Descriptive statistics
    st.subheader("Descriptive Statistics")
    st.dataframe(df.describe(include="all"))
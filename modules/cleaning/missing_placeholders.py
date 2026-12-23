
import streamlit as st
import pandas as pd
import numpy as np


def show_missing_placeholders(df):

    st.subheader("Missing Value Placeholders")

    st.write(
        "Replace selected values that represent "
        "missing data with actual missing values."
    )

    # 1. Select column
    selected_col = st.selectbox(
        "Select a column",
        df.columns.tolist()
    )

    # 2. Inspect unique values
    st.markdown("### Inspect Unique Values")

    col1, col2 = st.columns(2)

    col1.metric(
        "Unique Values",
        df[selected_col].nunique()
    )

    col2.metric(
        "Missing Values",
        df[selected_col].isnull().sum()
    )

    unique_summary = (
        df[selected_col].value_counts().reset_index()
    )

    unique_summary.columns = [
        "Unique Value",
        "Frequency"
    ]

    unique_summary["Unique Value"] = (
        unique_summary["Unique Value"].apply(repr)
    )

    st.dataframe(unique_summary)

    # 3. Select placeholders
    unique_values = (
        df[selected_col].dropna().unique().tolist()
    )

    selected_values = st.multiselect(
        "Select values to replace with NaN",
        unique_values,
        format_func=repr
    )

    if not selected_values:
        st.info("Select the missing value placeholders.")
        return

    # 4. Create temporary cleaned dataset
    cleaned_df = df.copy()

    mask = cleaned_df[selected_col].isin(
        selected_values
    )

    cleaned_df.loc[mask, selected_col] = np.nan

    # 5. Preview changes
    st.markdown("### Replacement Preview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Missing Values Before",
        df[selected_col].isnull().sum()
    )

    col2.metric(
        "Values to Replace",
        mask.sum()
    )

    col3.metric(
        "Missing Values After",
        cleaned_df[selected_col].isnull().sum()
    )

    preview = pd.DataFrame({
        "Before": df.loc[mask, selected_col].apply(repr),
        "After": "NaN"
    })

    st.dataframe(preview.drop_duplicates())

    # 6. Apply changes
    if st.button("Apply Placeholder Replacement"):

        st.session_state["df"] = cleaned_df

        st.rerun()

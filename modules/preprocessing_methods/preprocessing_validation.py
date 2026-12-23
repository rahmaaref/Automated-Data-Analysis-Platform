
import streamlit as st
import pandas as pd
import numpy as np


def show_preprocessing_validation(df):

    st.subheader("Final Preprocessing Validation")

    original_df = st.session_state["original_df"]

    numerical_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_cols = df.select_dtypes(
        include=["object", "category", "string", "bool"]
    ).columns.tolist()

    missing = df.isna().sum().sum()
    duplicates = df.duplicated().sum()

    infinite = np.isinf(
        df[numerical_cols].to_numpy(
            dtype=float,
            na_value=np.nan
        )
    ).sum()

    # 1. Dataset overview

    st.write("Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Numerical Columns", len(numerical_cols))
    col4.metric("Categorical Columns", len(categorical_cols))

    # 2. Data quality checks

    st.write("Data Quality Checks")

    col1, col2, col3 = st.columns(3)

    col1.metric("Missing Values", int(missing))
    col2.metric("Duplicate Rows", int(duplicates))
    col3.metric("Infinite Values", int(infinite))

    if missing > 0:
        st.warning("The dataset still contains missing values.")

    if duplicates > 0:
        st.warning("The dataset contains duplicate rows.")

    if infinite > 0:
        st.warning("The dataset contains infinite values.")

    if categorical_cols:
        st.info("Some categorical columns remain unencoded.")

    if missing == 0 and infinite == 0:
        st.success("No missing or infinite values detected.")

    # 3. Original vs current dataset

    st.write("Original vs Current Dataset")

    comparison = pd.DataFrame({
        "Property": [
            "Rows",
            "Columns",
            "Missing Values",
            "Numerical Columns"
        ],
        "Original": [
            original_df.shape[0],
            original_df.shape[1],
            original_df.isna().sum().sum(),
            len(original_df.select_dtypes(include="number").columns)
        ],
        "Current": [
            df.shape[0],
            df.shape[1],
            missing,
            len(numerical_cols)
        ]
    })

    st.dataframe(comparison)

    # 4. Added and removed columns

    added_cols = df.columns.difference(
        original_df.columns
    ).tolist()

    removed_cols = original_df.columns.difference(
        df.columns
    ).tolist()

    col1, col2 = st.columns(2)

    with col1:
        st.write("Added Columns:", len(added_cols))
        st.write(added_cols)

    with col2:
        st.write("Removed Columns:", len(removed_cols))
        st.write(removed_cols)

    # 5. Column information

    st.write("Final Column Information")

    column_info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isna().sum().values,
        "Unique Values": df.nunique().values
    })

    st.dataframe(column_info)

    # 6. Numerical statistics

    if numerical_cols:

        st.write("Final Numerical Statistics")

        statistics = pd.DataFrame({
            "Mean": df[numerical_cols].mean(),
            "Std": df[numerical_cols].std(ddof=0),
            "Min": df[numerical_cols].min(),
            "Max": df[numerical_cols].max()
        })

        st.dataframe(statistics.round(4))

    # 7. Final preview

    st.write("Final Dataset Preview")

    st.dataframe(df.head(10))

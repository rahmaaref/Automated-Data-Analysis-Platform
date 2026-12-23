
import streamlit as st
import pandas as pd


def show_text_standardization(df):

    st.subheader("Text Standardization")

    # 1. Identify text columns
    text_cols = df.select_dtypes(
        include=["object", "string", "category"]
    ).columns.tolist()

    if not text_cols:
        st.info("No text columns found.")
        return

    # 2. Select columns
    selected_cols = st.multiselect(
        "Select columns to standardize",
        text_cols
    )

    if not selected_cols:
        st.info("Please select at least one column.")
        return

    # 3. Display unique values before standardization
    st.markdown("### Inspect Unique Values")

    for col in selected_cols:

        with st.expander(f"Unique Values - {col}"):

            col1, col2 = st.columns(2)

            col1.metric(
                "Unique Values",
                df[col].nunique()
            )

            col2.metric(
                "Missing Values",
                df[col].isnull().sum()
            )

            unique_summary = (
                df[col].value_counts().reset_index()
            )

            unique_summary.columns = [
                "Unique Value",
                "Frequency"
            ]

            unique_summary["Unique Value"] = (
                unique_summary["Unique Value"].apply(repr)
            )

            st.dataframe(unique_summary)

    # 4. Select standardization operations
    st.markdown("### Standardization Options")

    remove_spaces = st.checkbox(
        "Remove leading and trailing spaces",
        value=True
    )

    remove_repeated_spaces = st.checkbox(
        "Remove repeated spaces"
    )

    case_option = st.selectbox(
        "Text case",
        [
            "Keep Original",
            "Lowercase",
            "Uppercase",
            "Title Case"
        ]
    )

    # 5. Prepare a temporary standardized dataset
    cleaned_df = df.copy()

    for col in selected_cols:

        text = cleaned_df[col].astype("string")

        if remove_spaces:
            text = text.str.strip()

        if remove_repeated_spaces:
            text = text.str.replace(
                r"\s+", " ", regex=True
            )

        if case_option == "Lowercase":
            text = text.str.lower()

        elif case_option == "Uppercase":
            text = text.str.upper()

        elif case_option == "Title Case":
            text = text.str.title()

        cleaned_df[col] = text


    # 6. Apply and save changes
    if st.button("Apply Text Standardization"):

        st.session_state["df"] = cleaned_df

        st.rerun()

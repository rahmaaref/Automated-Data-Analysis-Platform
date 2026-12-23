
import streamlit as st
import pandas as pd


def show_value_replacement(df):

    st.subheader("Value Replacement")

    st.write(
        "Correct incorrectly formatted values, "
        "spelling mistakes and inconsistent categories."
    )

    st.info(
        "Correct meaningful values before data type "
        "conversion to avoid losing information."
    )

    # 1. Select column
    selected_col = st.selectbox(
        "Select a column",
        df.columns.tolist()
    )

    original = df[selected_col]

    # 2. Inspect unique values
    st.markdown("### Inspect Unique Values")

    col1, col2 = st.columns(2)

    col1.metric(
        "Unique Values",
        original.nunique()
    )

    col2.metric(
        "Missing Values",
        original.isnull().sum()
    )

    unique_summary = (
        original.value_counts().reset_index()
    )

    unique_summary.columns = [
        "Unique Value",
        "Frequency"
    ]

    unique_summary["Unique Value"] = (
        unique_summary["Unique Value"].apply(repr)
    )

    st.dataframe(unique_summary)

    # 3. Select values to replace
    unique_values = (
        original.dropna().unique().tolist()
    )

    selected_values = st.multiselect(
        "Select values to replace",
        unique_values,
        format_func=repr
    )

    if not selected_values:
        st.info("Select at least one value.")
        return

    # 4. Enter replacement value
    if pd.api.types.is_numeric_dtype(original):

        replacement = st.number_input(
            "Enter replacement value",
            value=0.0
        )

    else:

        replacement = st.text_input(
            "Enter replacement value"
        )

        if replacement == "":
            st.info("Enter a replacement value.")
            return

    # 5. Identify selected values
    mask = original.isin(selected_values)

    # 6. Prepare temporary cleaned dataset
    cleaned_df = df.copy()

    try:

        if isinstance(original.dtype, pd.CategoricalDtype):

            cleaned_df[selected_col] = (
                original.astype("object")
            )

        cleaned_df[selected_col] = (
            cleaned_df[selected_col].mask(
                mask, replacement
            )
        )

    except (ValueError, TypeError):

        st.error(
            "The replacement is incompatible with "
            "the current data type."
        )
        return

    # 7. Preview replacement
    st.markdown("### Replacement Preview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Unique Values Before",
        original.nunique()
    )

    col2.metric(
        "Matching Rows",
        mask.sum()
    )

    col3.metric(
        "Unique Values After",
        cleaned_df[selected_col].nunique()
    )

    preview = pd.DataFrame({
        "Before": original[mask].apply(repr),
        "After": cleaned_df.loc[
            mask, selected_col
        ].apply(repr)
    })

    st.dataframe(preview.drop_duplicates())

    # 8. Apply changes
    if st.button("Apply Value Replacement"):

        st.session_state["df"] = cleaned_df

        st.rerun()

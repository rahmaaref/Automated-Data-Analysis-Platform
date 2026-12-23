
import streamlit as st
import pandas as pd
import numpy as np


def show_type_conversion(df):

    st.subheader("Data Type Conversion")

    st.info(
        "Recommended: Before converting data types, "
        "use Value Replacement to correct meaningful "
        "but incorrectly formatted values, such as "
        "'five' to '5' or '5 years' to '5'. "
        "This prevents unnecessary missing values."
    )

    if len(df.columns) == 0:
        st.info("No columns available.")
        return

    # 1. Display current data types
    st.markdown("### Current Data Types")

    type_summary = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values
    })

    st.dataframe(type_summary)

    # 2. Select column
    selected_col = st.selectbox(
        "Select a column to convert",
        df.columns.tolist()
    )

    original = df[selected_col]

    st.write("Current Data Type:", str(original.dtype))

    # 3. Inspect unique values
    with st.expander("Inspect Unique Values"):

        st.write("Unique Values:", original.nunique())

        st.write(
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

    # 4. Select target data type
    target_type = st.selectbox(
        "Select target data type",
        [
            "Numeric",
            "Integer",
            "Float",
            "String",
            "Category",
            "Datetime"
        ]
    )

    # Optional date format
    if target_type == "Datetime":

        date_format = st.text_input(
            "Date format (optional)",
            placeholder="%Y-%m-%d"
        )

    # 5. Prepare converted column
    try:

        if target_type == "Numeric":

            converted = pd.to_numeric(
                original,
                errors="coerce"
            )

        elif target_type == "Integer":

            numeric = pd.to_numeric(
                original,
                errors="coerce"
            )

            # Reject infinite and fractional values
            valid = (
                np.isfinite(numeric)
                & (numeric % 1 == 0)
                & (numeric >= -(2 ** 63))
                & (numeric < 2 ** 63)
            )

            numeric = numeric.where(valid)

            converted = numeric.astype("Int64")

        elif target_type == "Float":

            converted = pd.to_numeric(
                original,
                errors="coerce"
            ).astype("Float64")

        elif target_type == "String":

            converted = original.astype("string")

        elif target_type == "Category":

            converted = original.astype("category")

        elif target_type == "Datetime":

            converted = pd.to_datetime(
                original.astype("string"),
                format=date_format or None,
                errors="coerce"
            )

    except (ValueError, TypeError, OverflowError) as error:

        st.error(f"Conversion failed: {error}")
        return

    # 6. Detect failed conversions
    failed_mask = (
        original.notna()
        & converted.isna()
    )

    failed_count = failed_mask.sum()

    # 7. Preview conversion
    st.markdown("### Conversion Preview")

    col1, col2 = st.columns(2)

    col1.metric(
        "Original Data Type",
        str(original.dtype)
    )

    col2.metric(
        "New Data Type",
        str(converted.dtype)
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Missing Before",
        original.isnull().sum()
    )

    col2.metric(
        "Failed Conversions",
        failed_count
    )

    col3.metric(
        "Missing After",
        converted.isnull().sum()
    )

    preview = pd.DataFrame({
        "Before": original.apply(repr),
        "After": converted.apply(repr)
    })

    st.dataframe(preview.drop_duplicates())

    # 8. Display values that failed conversion
    allow_conversion = True

    if failed_count > 0:

        st.warning(
            f"{failed_count} non-missing values "
            "could not be converted."
        )

        st.warning(
            "Review the failed values below. "
            "If they contain meaningful information, "
            "return to Value Replacement and correct "
            "them before applying conversion."
        )

        failed_values = (
            original[failed_mask]
            .value_counts()
            .reset_index()
        )

        failed_values.columns = [
            "Invalid Value",
            "Frequency"
        ]

        failed_values["Invalid Value"] = (
            failed_values["Invalid Value"].apply(repr)
        )

        st.dataframe(failed_values)

        allow_conversion = st.checkbox(
            "Convert failed values to missing values",
            key=f"confirm_conversion_{selected_col}_{target_type}"
        )

    else:

        st.success(
            "All non-missing values were converted "
            "without introducing missing values."
        )

    # 9. Apply conversion
    if st.button(
        "Apply Data Type Conversion",
        disabled=not allow_conversion
    ):

        cleaned_df = df.copy()

        cleaned_df[selected_col] = converted

        st.session_state["df"] = cleaned_df

        st.rerun()

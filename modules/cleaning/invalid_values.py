
import streamlit as st
import pandas as pd
import numpy as np


def show_invalid_values(df):

    st.subheader("Invalid Values Handling")

    st.write(
        "Define validation rules to detect "
        "and handle logically incorrect values."
    )

    st.info(
        "Validation rules depend on the meaning "
        "of each column. An unusual value is not "
        "necessarily an invalid value."
    )

    # 1. Select column
    selected_col = st.selectbox(
        "Select a column to validate",
        df.columns.tolist()
    )

    original = df[selected_col]

    is_numeric = pd.api.types.is_numeric_dtype(
        original
    )

    st.write("Data Type:", str(original.dtype))

    # 2. Inspect unique values
    with st.expander("Inspect Unique Values"):

        st.write("Unique Values:", original.nunique())

        st.write(
            "Missing Values:",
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

    # 3. Define validation rules
    st.markdown("### Validation Rules")

    if is_numeric:

        st.write("Minimum Value:", original.min())
        st.write("Maximum Value:", original.max())

        rule = st.selectbox(
            "Select a validation rule",
            [
                "Minimum Allowed Value",
                "Maximum Allowed Value",
                "Allowed Range"
            ]
        )

        if rule == "Minimum Allowed Value":

            min_value = st.number_input(
                "Minimum allowed value",
                value=0.0
            )

            invalid_mask = original < min_value

        elif rule == "Maximum Allowed Value":

            max_value = st.number_input(
                "Maximum allowed value",
                value=100.0
            )

            invalid_mask = original > max_value

        elif rule == "Allowed Range":

            col1, col2 = st.columns(2)

            min_value = col1.number_input(
                "Minimum allowed value",
                value=0.0
            )

            max_value = col2.number_input(
                "Maximum allowed value",
                value=100.0
            )

            if min_value > max_value:

                st.error(
                    "Minimum cannot exceed maximum."
                )
                return

            invalid_mask = (
                (original < min_value)
                | (original > max_value)
            )

    else:

        unique_values = (
            original.dropna().unique().tolist()
        )

        rule = st.selectbox(
            "Select a validation rule",
            [
                "Allowed Values",
                "Forbidden Values"
            ]
        )

        selected_values = st.multiselect(
            "Select values",
            unique_values,
            format_func=repr
        )

        if not selected_values:

            st.info("Select at least one value.")
            return

        if rule == "Allowed Values":

            invalid_mask = (
                ~original.isin(selected_values)
            )

        else:

            invalid_mask = (
                original.isin(selected_values)
            )

    # 4. Exclude existing missing values
    invalid_mask = (
        invalid_mask & original.notna()
    ).fillna(False)

    invalid_count = invalid_mask.sum()

    # 5. Display detected invalid values
    st.markdown("### Validation Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rows", len(df))

    col2.metric(
        "Invalid Values",
        invalid_count
    )

    invalid_percentage = (
        invalid_count / len(df) * 100
        if len(df) > 0 else 0
    )

    col3.metric(
        "Invalid Percentage",
        f"{invalid_percentage:.2f}%"
    )

    if invalid_count == 0:

        st.success("No invalid values detected.")
        return

    invalid_summary = (
        original[invalid_mask]
        .value_counts()
        .reset_index()
    )

    invalid_summary.columns = [
        "Invalid Value",
        "Frequency"
    ]

    invalid_summary["Invalid Value"] = (
        invalid_summary["Invalid Value"].apply(repr)
    )

    st.dataframe(invalid_summary)

    # Display affected rows
    with st.expander("View Affected Rows"):

        st.dataframe(df.loc[invalid_mask])

    # 6. Select handling method
    st.markdown("### Handle Invalid Values")

    method = st.selectbox(
        "Select handling method",
        [
            "Detection Only",
            "Replace with Missing",
            "Replace with Constant",
            "Drop Rows"
        ]
    )

    if method == "Detection Only":

        st.info("No changes will be applied.")
        return

    # 7. Prepare temporary cleaned dataset
    cleaned_df = df.copy()

    if method == "Replace with Missing":

        cleaned_df[selected_col] = (
            original.mask(invalid_mask, np.nan)
        )

    elif method == "Replace with Constant":

        if is_numeric:

            replacement = st.number_input(
                "Enter replacement value",
                value=0.0
            )

            # Validate the replacement
            if rule == "Minimum Allowed Value":

                replacement_valid = (
                    replacement >= min_value
                )

            elif rule == "Maximum Allowed Value":

                replacement_valid = (
                    replacement <= max_value
                )

            else:

                replacement_valid = (
                    min_value <= replacement <= max_value
                )

        else:

            replacement = st.text_input(
                "Enter replacement value"
            )

            if replacement == "":
                return

            if rule == "Allowed Values":

                replacement_valid = (
                    replacement in selected_values
                )

            else:

                replacement_valid = (
                    replacement not in selected_values
                )

        if not replacement_valid:

            st.error(
                "The replacement value violates "
                "the selected validation rule."
            )
            return

        try:

            if isinstance(
                original.dtype, pd.CategoricalDtype
            ):

                cleaned_df[selected_col] = (
                    original.astype("object")
                )

            cleaned_df[selected_col] = (
                cleaned_df[selected_col].mask(
                    invalid_mask,
                    replacement
                )
            )

        except (ValueError, TypeError):

            st.error(
                "Replacement is incompatible "
                "with the current data type."
            )
            return

    elif method == "Drop Rows":

        cleaned_df = cleaned_df.loc[
            ~invalid_mask
        ].copy()

    # 8. Preview changes
    st.markdown("### Handling Preview")

    preview = pd.DataFrame({
        "Metric": [
            "Rows",
            "Missing Values in Column",
            "Invalid Values"
        ],
        "Before": [
            len(df),
            original.isnull().sum(),
            invalid_count
        ],
        "After": [
            len(cleaned_df),
            cleaned_df[selected_col].isnull().sum(),
            0
        ]
    })

    st.dataframe(preview)

    # 9. Apply changes
    if st.button("Apply Invalid Values Handling"):

        st.session_state["df"] = cleaned_df

        st.rerun()

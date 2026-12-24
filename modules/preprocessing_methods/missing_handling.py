
import streamlit as st
import pandas as pd


def show_missing_handling(df):

    st.subheader("Missing Values Handling")

    st.info(
        "Before handling missing values, standardize "
        "text, correct meaningful values, convert "
        "data types and handle invalid values."
    )

    # 1. Identify columns containing missing values
    missing_cols = df.columns[
        df.isnull().any()
    ].tolist()

    if not missing_cols:

        st.success("No missing values to handle.")
        return

    # 2. Display missing values summary
    st.markdown("### Missing Values Summary")

    missing_summary = pd.DataFrame({
        "Missing Count": df[missing_cols].isnull().sum(),
        "Missing Percentage (%)": (
            df[missing_cols].isnull().sum()
            / len(df) * 100
        ).round(2)
    })

    st.dataframe(missing_summary)

    # 3. Select column
    selected_col = st.selectbox(
        "Select a column to handle",
        missing_cols
    )

    original = df[selected_col]

    is_numeric = (
        pd.api.types.is_numeric_dtype(original)
        and not pd.api.types.is_bool_dtype(original)
    )

    st.write("Data Type:", str(original.dtype))

    # 4. Inspect selected column
    st.markdown("### Column Inspection")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Values", len(original))

    col2.metric(
        "Missing Values",
        original.isnull().sum()
    )

    col3.metric(
        "Missing Percentage",
        f"{original.isnull().mean() * 100:.2f}%"
    )

    with st.expander("Inspect Unique Values"):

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

    # 5. Display descriptive statistics
    with st.expander("Descriptive Statistics"):

        st.dataframe(original.describe())

    # Recommend Mean or Median based on skewness
    if is_numeric:

        skew = original.skew()
        
        if pd.isna(skew):
            st.info("Not enough values to recommend a method.")

        elif abs(skew) <= 1:
            st.success(f"Recommended: Mean (skew = {skew:.2f})")

        else:
            st.success(f"Recommended: Median (skew = {skew:.2f})")
            
    # 6. Select handling strategy
    st.markdown("### Handling Strategy")

    strategies = [
        "Mode",
        "Constant Value",
        "Drop Rows",
        "Drop Column"
    ]

    if is_numeric:

        strategies = [
            "Mean",
            "Median"
        ] + strategies

    strategy = st.selectbox(
        "Select a handling strategy",
        strategies
    )

    # 7. Determine replacement value
    replacement = None

    if strategy == "Mean":

        replacement = original.mean()

    elif strategy == "Median":

        replacement = original.median()

    elif strategy == "Mode":

        modes = original.mode()

        if modes.empty:

            st.warning("No mode is available.")
            return

        replacement = st.selectbox(
            "Select the most frequent value",
            modes.tolist(),
            format_func=repr
        )

    elif strategy == "Constant Value":

        if is_numeric:

            replacement = st.number_input(
                "Enter replacement value",
                value=0.0
            )

        elif pd.api.types.is_bool_dtype(original):

            replacement = st.selectbox(
                "Enter replacement value",
                [True, False]
            )

        elif pd.api.types.is_datetime64_any_dtype(
            original
        ):

            replacement = pd.Timestamp(
                st.date_input("Enter replacement date")
            )

        else:

            replacement = st.text_input(
                "Enter replacement value",
                value="Unknown"
            )

            if replacement.strip() == "":

                st.warning("Enter a valid replacement.")
                return

    # 8. Prepare temporary cleaned dataset
    cleaned_df = df.copy()

    if strategy == "Drop Rows":

        cleaned_df = cleaned_df.dropna(
            subset=[selected_col]
        )

    elif strategy == "Drop Column":

        if len(df.columns) == 1:

            st.warning(
                "Cannot remove the only remaining column."
            )
            return

        cleaned_df = cleaned_df.drop(
            columns=[selected_col]
        )

    else:

        if pd.isna(replacement):

            st.warning(
                "No valid replacement value is available. "
                "Try another strategy."
            )
            return

        st.write("Replacement Value:", replacement)

        try:

            series = original.copy()

            # Add new category when necessary
            if isinstance(series.dtype, pd.CategoricalDtype):

                if replacement not in series.cat.categories:

                    series = series.cat.add_categories(
                        [replacement]
                    )

            # Preserve decimal replacement values
            if pd.api.types.is_integer_dtype(series):

                if replacement % 1 != 0:

                    series = series.astype("Float64")

            cleaned_df[selected_col] = (
                series.fillna(replacement)
            )

        except (ValueError, TypeError, OverflowError):

            st.error(
                "Replacement is incompatible with "
                "the current data type."
            )
            return




    # 9. Confirm destructive operations
    confirm = True

    if strategy in ["Drop Rows", "Drop Column"]:

        st.warning(
            "This operation removes data from "
            "the working dataset."
        )

        confirm = st.checkbox(
            "I confirm the removal."
        )

    # 10. Apply changes
    if st.button(
        "Apply Missing Values Handling",
        disabled=not confirm
    ):

        st.session_state["df"] = (
            cleaned_df.reset_index(drop=True)
        )

        st.rerun()


import streamlit as st
import pandas as pd

def show_descriptive_statistics(df):

    st.subheader("Descriptive Statistics")

    st.write(
        "Summarize the main characteristics "
        "of numerical and categorical columns."
    )

    # 1. Identify numerical and categorical columns
    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_cols = df.select_dtypes(
        include=["object", "string", "category", "bool"]
    ).columns.tolist()

    # 2. Select analysis type
    analysis_type = st.radio(
        "Select analysis type",
        [
            "Numerical Statistics",
            "Categorical Statistics"
        ],
        horizontal=True
    )

    # 3. Numerical statistics
    if analysis_type == "Numerical Statistics":

        if not numeric_cols:

            st.info("No numerical columns found.")
            return

        selected_cols = st.multiselect(
            "Select numerical columns",
            numeric_cols,
            default=numeric_cols
        )

        if not selected_cols:

            st.info("Select at least one column.")
            return

        selected_data = df[selected_cols]

        # Calculate numerical statistics
        statistics = pd.DataFrame({
            "Count": selected_data.count(),

            "Missing": selected_data.isnull().sum(),

            "Mean": selected_data.mean(),

            "Median": selected_data.median(),

            "Standard Deviation": selected_data.std(),

            "Variance": selected_data.var(),

            "Minimum": selected_data.min(),

            "Maximum": selected_data.max(),

            "Range": (
                selected_data.max()
                - selected_data.min()
            ),

            "Q1": selected_data.quantile(0.25),

            "Q3": selected_data.quantile(0.75),

            "IQR": (
                selected_data.quantile(0.75)
                - selected_data.quantile(0.25)
            )
        })

        st.markdown("### Numerical Summary")

        st.dataframe(
            statistics.round(4)
        )

        # Calculate mode separately
        st.markdown("### Mode")

        mode_results = []

        for col in selected_cols:

            modes = df[col].mode()

            mode_results.append({
                "Column": col,

                "Mode": ", ".join(
                    modes.astype(str).tolist()
                ) if not modes.empty else "N/A",

                "Number of Modes": len(modes)
            })

        st.dataframe(
            pd.DataFrame(mode_results)
        )

    # 4. Categorical statistics
    elif analysis_type == "Categorical Statistics":

        if not categorical_cols:

            st.info("No categorical columns found.")
            return

        selected_cols = st.multiselect(
            "Select categorical columns",
            categorical_cols,
            default=categorical_cols
        )

        if not selected_cols:

            st.info("Select at least one column.")
            return

        results = []

        for col in selected_cols:

            series = df[col]

            modes = series.mode()

            frequencies = series.value_counts()

            if frequencies.empty:

                top_frequency = 0

            else:

                top_frequency = frequencies.max()

            results.append({

                "Column": col,

                "Count": series.count(),

                "Missing": series.isnull().sum(),

                "Unique": series.nunique(),

                "Mode": ", ".join(
                    modes.astype(str).tolist()
                ) if not modes.empty else "N/A",

                "Frequency": top_frequency

            })

        st.markdown("### Categorical Summary")

        statistics = pd.DataFrame(results)

        st.dataframe(statistics)

    st.info(
        "Descriptive statistics are calculated "
        "using the current working dataset. "
        "No data is modified."
    )
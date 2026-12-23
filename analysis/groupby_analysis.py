
import streamlit as st


def show_groupby_analysis(df):

    st.subheader("Group-by Aggregation")

    numerical_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numerical_cols:
        st.warning("No numerical columns available.")
        return

    group_col = st.selectbox(
        "Select grouping column",
        df.columns
    )

    value_col = st.selectbox(
        "Select numerical column",
        numerical_cols
    )

    operation = st.selectbox(
        "Select aggregation operation",
        ["count", "mean", "median", "sum", "min", "max"]
    )

    if st.button("Calculate"):

        result = df.groupby(group_col)[value_col].agg(operation)

        st.dataframe(result.reset_index())

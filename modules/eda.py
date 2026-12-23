
import streamlit as st

from modules.analysis.descriptive_statistics import (
    show_descriptive_statistics
)

from modules.analysis.frequency_distribution import (
    show_frequency_distribution
)

from modules.analysis.groupby_analysis import (
    show_groupby_analysis
)

from modules.analysis.correlation_analysis import (
    show_correlation_analysis
)

from modules.analysis.column_relationships import (
    show_column_relationships
)

def show_eda(df):

    st.header("Exploratory Data Analysis")

    st.write(
        "Explore the dataset, summarize its "
        "characteristics and discover patterns."
    )

    st.subheader("Current Dataset")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Rows", df.shape[0])

    col2.metric("Columns", df.shape[1])

    col3.metric(
        "Numerical Columns",
        len(df.select_dtypes(include="number").columns)
    )

    col4.metric(
        "Categorical Columns",
        len(
            df.select_dtypes(
                include=[
                    "object",
                    "string",
                    "category",
                    "bool"
                ]
            ).columns
        )
    )

    st.divider()

    operation = st.selectbox(
        "Select an analysis operation",
        [
            "Descriptive Statistics",
            "Frequency Distribution",
            "Group-by Aggregation",
            "Correlation Analysis",
            "Relationships Between Columns"
        ]
    )

    if operation == "Descriptive Statistics":
        show_descriptive_statistics(df)

    elif operation == "Frequency Distribution":
        show_frequency_distribution(df)

    elif operation == "Group-by Aggregation":
        show_groupby_analysis(df)

    elif operation == "Correlation Analysis":
        show_correlation_analysis(df)

    elif operation == "Relationships Between Columns":
        show_column_relationships(df)
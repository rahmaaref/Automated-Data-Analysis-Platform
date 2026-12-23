
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def show_column_relationships(df):

    st.subheader("Column Relationships")

    if len(df.columns) < 2:
        st.warning("At least two columns are required.")
        return

    numerical_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    col1 = st.selectbox(
        "Select first column",
        df.columns
    )

    col2 = st.selectbox(
        "Select second column",
        [col for col in df.columns if col != col1]
    )

    if st.button("Analyze Relationship"):

        # Case 1: Numerical vs Numerical
        if col1 in numerical_cols and col2 in numerical_cols:

            fig, ax = plt.subplots(figsize=(8, 5))

            sns.scatterplot(
                data=df,
                x=col1,
                y=col2,
                ax=ax
            )

            st.pyplot(fig)
            plt.close(fig)

        # Case 2: Numerical vs Categorical
        elif col1 in numerical_cols or col2 in numerical_cols:

            if col1 in numerical_cols:
                numerical_col = col1
                categorical_col = col2
            else:
                numerical_col = col2
                categorical_col = col1

            result = df.groupby(
                categorical_col
            )[numerical_col].mean()

            st.write("Average Value per Category")
            st.dataframe(result.reset_index())

        # Case 3: Categorical vs Categorical
        else:

            result = pd.crosstab(df[col1], df[col2])

            st.write("Cross-tabulation Table")
            st.dataframe(result)

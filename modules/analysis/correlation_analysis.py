
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


def show_correlation_analysis(df):

    st.subheader("Correlation Analysis")

    numerical_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(numerical_cols) < 2:
        st.warning("At least two numerical columns are required.")
        return

    selected_cols = st.multiselect(
        "Select numerical columns",
        numerical_cols
    )

    if st.button("Calculate Correlation"):

        if len(selected_cols) < 2:
            st.warning("Select at least two columns.")
            return

        data = df[selected_cols].replace(
            [np.inf, -np.inf], np.nan
        )

        corr = data.corr(method="pearson")

        st.write("Correlation Matrix")
        st.dataframe(corr.round(2))

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.heatmap(
            corr,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            vmin=-1,
            vmax=1,
            ax=ax
        )

        st.pyplot(fig)
        plt.close(fig)

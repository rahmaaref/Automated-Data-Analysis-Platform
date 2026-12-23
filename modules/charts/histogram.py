
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from modules.charts.download_chart import download_chart

def show_histogram(df):

    st.subheader("Histogram")

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric_cols:
        st.warning("No numerical columns found.")
        return

    selected_col = st.selectbox(
        "Choose a numerical column",
        numeric_cols
    )

    if st.button("Generate Histogram"):

        data = df[selected_col].replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        if data.empty:
            st.warning("No valid values found.")
            return

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.hist(
            data,
            bins=20,
            edgecolor="black"
        )

        ax.set_title(f"Distribution of {selected_col}")
        ax.set_xlabel(selected_col)
        ax.set_ylabel("Frequency")

        plt.tight_layout()
        st.pyplot(fig)
        download_chart(fig, "histogram")
        plt.close(fig)

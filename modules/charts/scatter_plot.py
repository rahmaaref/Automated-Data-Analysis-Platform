
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from modules.charts.download_chart import download_chart

def show_scatter_plot(df):

    st.subheader("Scatter Plot")

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(numeric_cols) < 2:
        st.warning("At least two numerical columns are required.")
        return

    col1, col2 = st.columns(2)

    x_col = col1.selectbox(
        "X-axis",
        numeric_cols
    )

    y_col = col2.selectbox(
        "Y-axis",
        [col for col in numeric_cols if col != x_col]
    )

    if st.button("Generate Scatter Plot"):

        data = df[[x_col, y_col]].replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        if data.empty:
            st.warning("No valid observations found.")
            return

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.scatter(
            data[x_col],
            data[y_col],
            s=15,
            alpha=0.4
        )

        ax.set_title(f"{x_col} vs {y_col}")
        ax.set_xlabel(x_col)
        ax.set_ylabel(y_col)

        plt.tight_layout()
        st.pyplot(fig)
        download_chart(fig, "scatter_plot")
        plt.close(fig)


import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from modules.charts.download_chart import download_chart

def show_line_chart(df):

    st.subheader("Line Chart")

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

    if st.button("Generate Line Chart"):

        data = df[[x_col, y_col]].replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        data = data.groupby(x_col)[y_col].mean().reset_index()

        data = data.sort_values(x_col)

        if len(data) < 2:
            st.warning("Not enough valid observations.")
            return

        fig, ax = plt.subplots(figsize=(10, 5))

        sns.lineplot(
            data=data,
            x=x_col,
            y=y_col,
            marker="o",
            ax=ax
        )

        ax.set_title(f"Average {y_col} by {x_col}")
        ax.set_xlabel(x_col)
        ax.set_ylabel(f"Average {y_col}")

        plt.tight_layout()
        st.pyplot(fig)
        download_chart(fig, "line_chart")
        plt.close(fig)

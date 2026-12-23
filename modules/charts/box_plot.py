
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from modules.charts.download_chart import download_chart

def show_box_plot(df):

    st.subheader("Box Plot")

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

    if st.button("Generate Box Plot"):

        data = df[selected_col].replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        if data.empty:
            st.warning("No valid values found.")
            return

        fig, ax = plt.subplots(figsize=(6, 5))

        ax.boxplot(data)

        ax.set_title(f"Box Plot of {selected_col}")
        ax.set_ylabel(selected_col)

        plt.tight_layout()
        st.pyplot(fig)
        download_chart(fig, "box_plot")
        plt.close(fig)

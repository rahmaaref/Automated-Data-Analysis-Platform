
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from modules.charts.download_chart import download_chart

def show_correlation_heatmap(df):

    st.subheader("Correlation Heatmap")

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if len(numeric_cols) < 2:
        st.warning("At least two numerical columns are required.")
        return

    selected_cols = st.multiselect(
        "Select numerical columns",
        numeric_cols,
        default=numeric_cols[:5]
    )

    if st.button("Generate Heatmap"):

        if len(selected_cols) < 2:
            st.warning("Select at least two columns.")
            return

        data = df[selected_cols].replace(
            [np.inf, -np.inf], np.nan
        )

        corr = data.corr(min_periods=3)

        if corr.isna().all().all():
            st.warning("Not enough valid data.")
            return

        fig, ax = plt.subplots(figsize=(10, 7))

        sns.heatmap(
            corr,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            vmin=-1,
            vmax=1,
            center=0,
            linewidths=0.5,
            ax=ax
        )

        ax.set_title("Correlation Between Selected Columns")

        plt.xticks(rotation=45, ha="right")
        plt.yticks(rotation=0)

        plt.tight_layout()
        st.pyplot(fig)
        download_chart(fig, "correlation_heatmap")
        plt.close(fig)

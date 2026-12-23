import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def show_missing_detection(df):

    st.subheader("Missing Values Detection")

    missing_count = df.isnull().sum()

    missing_percentage = (
        missing_count / len(df) * 100
    ).round(2)

    missing_summary = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing Percentage (%)": missing_percentage
    })

    missing_summary = missing_summary[
        missing_summary["Missing Count"] > 0
    ]

    missing_summary = missing_summary.sort_values(
        by="Missing Percentage (%)",
        ascending=False
    )

    if missing_summary.empty:

        st.success("No missing values found.")

    else:

        st.dataframe(missing_summary)

        fig, ax = plt.subplots(figsize=(10, 6))

        sns.barplot(
            data=missing_summary,
            x="Missing Percentage (%)",
            y=missing_summary.index,
            color="steelblue",
            ax=ax
        )

        ax.set_title("Missing Values Percentage by Column")
        ax.set_xlabel("Missing Percentage (%)")
        ax.set_ylabel("Columns")
        ax.set_xlim(0, 100)

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)
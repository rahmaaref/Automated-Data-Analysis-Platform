
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from modules.charts.download_chart import download_chart

def show_pie_chart(df):

    st.subheader("Pie Chart")

    selected_col = st.selectbox(
        "Choose a column",
        df.columns
    )

    multi_response = st.checkbox(
        "Multiple responses in each cell"
    )

    if multi_response:
        separator = st.text_input("Separator", value=";")

    if st.button("Generate Pie Chart"):

        data = df[selected_col].dropna()

        if multi_response:

            if not separator:
                st.warning("Enter a valid separator.")
                return

            data = (
                data.astype(str)
                .str.split(separator, regex=False)
                .explode()
                .str.strip()
            )

            data = data[data != ""]

        counts = data.value_counts()
        counts = counts[counts > 0]

        if counts.empty:
            st.warning("No valid values found.")
            return

        # Keep the top 10 categories
        if len(counts) > 10:

            others = counts.iloc[10:].sum()

            counts = pd.concat([
                counts.head(10),
                pd.Series(
                    [others],
                    index=["Others (remaining categories)"]
                )
            ])

        fig, ax = plt.subplots(figsize=(8, 6))

        ax.pie(
            counts,
            labels=counts.index.astype(str),
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title(f"Distribution of {selected_col}")

        plt.tight_layout()
        st.pyplot(fig)
        download_chart(fig, "pie_chart")
        plt.close(fig)

        if multi_response:
            st.caption(
                "Percentages represent individual responses."
            )

import streamlit as st
import matplotlib.pyplot as plt
from modules.charts.download_chart import download_chart

def show_bar_chart(df):

    st.subheader("Bar Chart")

    selected_col = st.selectbox(
        "Choose a column",
        df.columns
    )

    multi_response = st.checkbox(
        "Multiple responses in each cell"
    )

    if multi_response:
        separator = st.text_input("Separator", value=";")

    if st.button("Generate Bar Chart"):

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

        counts = data.value_counts().head(20)

        if counts.empty:
            st.warning("No valid values found.")
            return

        fig, ax = plt.subplots(figsize=(10, 5))

        counts.plot(
            kind="bar",
            ax=ax,
            edgecolor="black"
        )

        ax.set_title(f"Counts of {selected_col}")
        ax.set_xlabel(selected_col)
        ax.set_ylabel("Frequency")

        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        st.pyplot(fig)
        download_chart(fig, "bar_chart")
        plt.close(fig)

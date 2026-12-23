
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def show_frequency_distribution(df):

    st.subheader("Frequency Distribution")

    selected_col = st.selectbox(
        "Select column",
        df.columns
    )

    multi_response = st.checkbox(
        "Column contains multiple responses"
    )

    if multi_response:
        separator = st.text_input("Separator", value=";")

    if st.button("Calculate Frequency"):

        data = df[selected_col].dropna()

        if multi_response:

            if not separator:
                st.warning("Enter a separator.")
                return

            data = data.astype(str).str.split(
                separator, regex=False
            ).explode().str.strip()

            data = data[data != ""]

        counts = data.value_counts()
        counts = counts[counts > 0]

        if counts.empty:
            st.warning("No values available.")
            return

        result = pd.DataFrame({
            "Frequency": counts,
            "Percentage": (counts / counts.sum() * 100).round(2)
        })

        st.dataframe(result)

        fig, ax = plt.subplots(figsize=(10, 5))

        counts.head(20).plot(kind="bar", ax=ax)

        ax.set_xlabel(selected_col)
        ax.set_ylabel("Frequency")

        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

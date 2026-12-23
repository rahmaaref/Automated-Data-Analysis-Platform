
import streamlit as st
import pandas as pd
from sklearn.preprocessing import MultiLabelBinarizer

def show_multi_hot_encoding(df):

    st.subheader("Multi-Hot Encoding")

    categorical_cols = df.select_dtypes(
        include=["object", "category", "string"]
    ).columns.tolist()

    if not categorical_cols:
        st.warning("No categorical columns found.")
        return

    selected_col = st.selectbox(
        "Select a multi-response column",
        categorical_cols
    )

    separator = st.text_input("Response separator", value=";")

    st.write("Original values:")
    st.dataframe(df[selected_col].value_counts())

    if not separator:
        st.warning("Enter a valid separator.")
        return

    if df[selected_col].isna().any():
        st.warning("Handle missing values before encoding.")
        return

    responses = df[selected_col].astype(str).apply(
        lambda value: [
            item.strip()
            for item in value.split(separator)
            if item.strip()
        ]
    )

    encoder = MultiLabelBinarizer()

    encoded = pd.DataFrame(
        encoder.fit_transform(responses),
        columns=[
            f"{selected_col}_{category}"
            for category in encoder.classes_
        ],
        index=df.index
    )

    if encoded.empty:
        st.warning("No valid responses found.")
        return

    st.write("Encoding Preview:")
    st.dataframe(encoded.head(10))

    st.write("Number of new columns:", encoded.shape[1])

    remaining_df = df.drop(columns=[selected_col])

    if encoded.columns.duplicated().any() or \
       encoded.columns.isin(remaining_df.columns).any():
        st.warning("Encoding would create duplicate column names.")
        return

    if st.button("Apply Multi-Hot Encoding"):

        df = pd.concat(
            [remaining_df, encoded],
            axis=1
        )

        st.session_state["df"] = df

        st.rerun()
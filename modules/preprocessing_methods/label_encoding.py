
import streamlit as st
import pandas as pd
from sklearn.preprocessing import OrdinalEncoder

def show_label_encoding(df):

    st.subheader("Label Encoding (Ordinal)")

    categorical_cols = df.select_dtypes(
        include=["object", "category", "string", "bool"]
    ).columns.tolist()

    if not categorical_cols:
        st.warning("No categorical columns found.")
        return

    selected_col = st.selectbox(
        "Select an ordinal column",
        categorical_cols
    )

    if df[selected_col].isna().any():
        st.warning("Handle missing values before encoding.")
        return

    categories = df[selected_col].unique().tolist()

    st.write("Unique categories:")
    st.write(categories)

    ordered_categories = st.multiselect(
        "Select categories in order from lowest to highest",
        categories
    )

    if len(ordered_categories) != len(categories):
        st.info("Select all categories in the correct order.")
        return

    encoder = OrdinalEncoder(
        categories=[ordered_categories],
        dtype=int
    )

    encoded = encoder.fit_transform(
        df[[selected_col]]
    ).ravel()

    mapping = pd.DataFrame({
        "Category": ordered_categories,
        "Encoded Value": range(len(ordered_categories))
    })

    st.write("Encoding Mapping:")
    st.dataframe(mapping)

    preview = pd.DataFrame({
        "Original": df[selected_col],
        "Encoded": encoded
    })

    st.write("Preview:")
    st.dataframe(preview.head(10))

    if st.button("Apply Label Encoding"):

        df = df.copy()
        df[selected_col] = encoded

        st.session_state["df"] = df

        st.rerun()
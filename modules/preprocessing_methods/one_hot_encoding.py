
import streamlit as st
import pandas as pd


def show_one_hot_encoding(df):

    st.subheader("One-Hot Encoding")

    categorical_cols = df.select_dtypes(
        include=["object", "category", "string", "bool"]
    ).columns.tolist()

    if not categorical_cols:
        st.warning("No categorical columns found.")
        return

    selected_col = st.selectbox(
        "Select a nominal column",
        categorical_cols
    )

    st.write("Unique categories:")
    st.dataframe(df[selected_col].value_counts())

    if df[selected_col].isna().any():
        st.warning("Handle missing values before encoding.")
        return

    encoded = pd.get_dummies(
        df[selected_col],
        prefix=selected_col,
        dtype=int
    )

    st.write("Encoding Preview:")
    st.dataframe(encoded.head(10))

    st.write("Number of new columns:", encoded.shape[1])

    remaining_df = df.drop(columns=[selected_col])

    if encoded.columns.duplicated().any() or \
       encoded.columns.isin(remaining_df.columns).any():
        st.warning("Encoding would create duplicate column names.")
        return

    if st.button("Apply One-Hot Encoding"):

        df = pd.concat(
            [remaining_df, encoded],
            axis=1
        )

        st.session_state["df"] = df

        st.rerun()

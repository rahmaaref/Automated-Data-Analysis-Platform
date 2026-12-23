
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler


def show_normalization(df):

    st.subheader("Normalization")

    numerical_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numerical_cols:
        st.warning("No numerical columns found.")
        return

    selected_cols = st.multiselect(
        "Select numerical columns",
        numerical_cols
    )

    if not selected_cols:
        st.info("Select at least one column.")
        return

    data = df[selected_cols]

    if data.isna().any().any():
        st.warning("Handle missing values before normalization.")
        return

    if np.isinf(data.to_numpy(dtype=float)).any():
        st.warning("Handle infinite values before normalization.")
        return

    scaler = MinMaxScaler()

    normalized = pd.DataFrame(
        scaler.fit_transform(data),
        columns=selected_cols,
        index=df.index
    )

    st.write("Before Normalization:")
    st.dataframe(data.head(10))

    st.write("After Normalization:")
    st.dataframe(normalized.head(10))

    summary = pd.DataFrame({
        "Original Min": data.min(),
        "Original Max": data.max(),
        "New Min": normalized.min(),
        "New Max": normalized.max()
    })

    st.write("Statistical Comparison:")
    st.dataframe(summary.round(4))

    if st.button("Apply Normalization"):

        df = df.copy()

        df[selected_cols] = normalized

        st.session_state["df"] = df

        st.rerun()

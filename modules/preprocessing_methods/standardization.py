
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler


def show_standardization(df):

    st.subheader("Standardization")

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
        st.warning("Handle missing values before standardization.")
        return

    if np.isinf(data.to_numpy(dtype=float)).any():
        st.warning("Handle infinite values before standardization.")
        return

    scaler = StandardScaler()

    standardized = pd.DataFrame(
        scaler.fit_transform(data),
        columns=selected_cols,
        index=df.index
    )

    st.write("Before Standardization:")
    st.dataframe(data.head(10))

    st.write("After Standardization:")
    st.dataframe(standardized.head(10))

    summary = pd.DataFrame({
        "Original Mean": data.mean(),
        "Original Std": data.std(ddof=0),
        "New Mean": standardized.mean(),
        "New Std": standardized.std(ddof=0)
    })

    st.write("Statistical Comparison:")
    st.dataframe(summary.round(4))

    if st.button("Apply Standardization"):

        df = df.copy()

        df[selected_cols] = standardized

        st.session_state["df"] = df

        st.rerun()

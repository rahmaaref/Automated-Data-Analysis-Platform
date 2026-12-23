import streamlit as st
import pandas as pd
import hashlib


def load_dataset():

    uploaded_file = st.file_uploader(
        "Upload your dataset",
        type=["csv", "xlsx"]
    )

    if uploaded_file is None:

        st.session_state.pop("df", None)
        st.session_state.pop("original_df", None)
        st.session_state.pop("dataset_id", None)

        return None

    file_id = hashlib.sha256(
        uploaded_file.getvalue()
    ).hexdigest()

    if uploaded_file.name.lower().endswith(".csv"):

        dataset_id = (file_id, None)

        if st.session_state.get("dataset_id") != dataset_id:

            df = pd.read_csv(uploaded_file)

    elif uploaded_file.name.lower().endswith(".xlsx"):

        excel_file = pd.ExcelFile(uploaded_file)

        selected_sheet = st.selectbox(
            "Select a sheet",
            excel_file.sheet_names
        )

        dataset_id = (file_id, selected_sheet)

        if st.session_state.get("dataset_id") != dataset_id:

            df = pd.read_excel(
                excel_file,
                sheet_name=selected_sheet
            )

    # Store the dataset only when the source changes
    if st.session_state.get("dataset_id") != dataset_id:

        st.session_state["original_df"] = df.copy()
        st.session_state["df"] = df.copy()
        st.session_state["dataset_id"] = dataset_id

    st.success("Dataset uploaded successfully!")

    return st.session_state["df"]
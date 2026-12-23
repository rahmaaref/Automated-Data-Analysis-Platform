import streamlit as st

from modules.data_loader import load_dataset
from modules.dashboard import show_dashboard
from modules.data_explorer import show_data_explorer
from modules.export import show_export

from modules.data_cleaning import show_data_cleaning
from modules.eda import show_eda
from modules.preprocessing import show_preprocessing
from modules.visualization import show_visualization


st.set_page_config(
    page_title="Automated Data Analysis Platform",
    page_icon="📊",
    layout="wide"
)

st.title("Automated Data Analysis Platform")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Dashboard",
        "Data Explorer",
        "Data Cleaning",
        "Exploratory Data Analysis",
        "Data Preprocessing",
        "Data Visualization",
        "Export & Download"
    ]
)

df = load_dataset()

if df is not None:

    if "df" not in st.session_state:
        st.session_state["df"] = df.copy()

    if "original_df" not in st.session_state:
        st.session_state["original_df"] = df.copy()

    df = st.session_state["df"]

    if page == "Dashboard":
        show_dashboard(df)

    elif page == "Data Explorer":
        show_data_explorer(df)

    elif page == "Data Cleaning":
        show_data_cleaning(df)

    elif page == "Exploratory Data Analysis":
        show_eda(df)

    elif page == "Data Preprocessing":
        show_preprocessing(df)

    elif page == "Data Visualization":
        show_visualization(df)

    elif page == "Export & Download":
        show_export(df)

else:
    st.info("Please upload a CSV or Excel dataset.")
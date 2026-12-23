
import streamlit as st

from modules.data_loader import load_dataset
from modules.dashboard import show_dashboard
from modules.data_explorer import show_data_explorer
from modules.export import show_export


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
        "Export & Download"
    ]
)

df = load_dataset()

if df is not None:

    if page == "Dashboard":
        show_dashboard(df)

    elif page == "Data Explorer":
        show_data_explorer(df)

    elif page == "Export & Download":
        show_export(df)

else:
    st.info("Please upload a CSV or Excel dataset.")

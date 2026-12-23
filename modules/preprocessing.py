
import streamlit as st
from modules.preprocessing_methods.missing_handling import show_missing_handling
from modules.preprocessing_methods.label_encoding import show_label_encoding
from modules.preprocessing_methods.one_hot_encoding import show_one_hot_encoding
from modules.preprocessing_methods.multi_hot_encoding import show_multi_hot_encoding
from modules.preprocessing_methods.standardization import show_standardization
from modules.preprocessing_methods.normalization import show_normalization
from modules.preprocessing_methods.preprocessing_validation import show_preprocessing_validation

def show_preprocessing(df):

    st.header("Data Preprocessing")

    if df.empty:
        st.warning("The dataset is empty.")
        return

    st.dataframe(df.head())

    operation = st.selectbox(
        "Choose a preprocessing operation",
        [
            "Missing Values Handling",
            "Ordinal Encoding",
            "One-Hot Encoding",
            "Multi-Hot Encoding",
            "Standardization",
            "Normalization",
            "Final Preprocessing Validation"
        ]
    )

    if operation == "Missing Values Handling":
        show_missing_handling(df)

    elif operation == "Ordinal Encoding":
        show_label_encoding(df)
    
    elif operation == "One-Hot Encoding":
        show_one_hot_encoding(df)

    elif operation == "Multi-Hot Encoding":
        show_multi_hot_encoding(df)
        
    elif operation == "Standardization":
        show_standardization(df)
        
    elif operation == "Normalization":
        show_normalization(df)
        
    elif operation == "Final Preprocessing Validation":
        show_preprocessing_validation(df)
        
    else:
        st.info(f"{operation} will be implemented later.")

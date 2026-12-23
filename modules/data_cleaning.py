import streamlit as st

from modules.cleaning.missing_detection import (
    show_missing_detection
)

from modules.cleaning.text_standardization import (
    show_text_standardization
)

from modules.cleaning.missing_placeholders import (
    show_missing_placeholders
)

from modules.cleaning.value_replacement import (
    show_value_replacement
)

from modules.cleaning.type_conversion import (
    show_type_conversion
)

from modules.cleaning.invalid_values import (
    show_invalid_values
)

from modules.cleaning.duplicates import (
    show_duplicates
)

from modules.cleaning.outlier_detection import (
    show_outlier_detection
)

from modules.cleaning.cleaning_validation import (
    show_cleaning_validation
)

from modules.cleaning.multi_response_handling import (
    show_multi_response_handling
)
def show_data_cleaning(df):

    st.header("Data Cleaning")

    st.write(
        "Detect and handle data quality problems "
        "in your dataset."
    )

    st.subheader("Current Dataset")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())
    col4.metric("Duplicate Rows", df.duplicated().sum())

    st.dataframe(df.head())

    # Reset Dataset
    if st.button("Reset Dataset"):

        st.session_state["df"] = (
            st.session_state["original_df"].copy()
        )

        st.rerun()

    st.divider()

    operation = st.selectbox(
        "Select a cleaning operation",
        [
            "Missing Values Detection",
            "Text Standardization",
            "Missing Value Placeholders",
            "Value Replacement",
            "Data Type Conversion",
            "Invalid Values", 
            "Duplicate Detection and Removal",
            "Outlier Detection",
            "Multi-Response Handling"
            "Final Cleaning Validation",
        ]
    )

    if operation == "Missing Values Detection":
        show_missing_detection(df)

    elif operation == "Text Standardization":
        show_text_standardization(df)
        
    elif operation == "Missing Value Placeholders":
        show_missing_placeholders(df)
    
    elif operation == "Value Replacement":
        show_value_replacement(df)
    
    elif operation == "Data Type Conversion":
        show_type_conversion(df)
        
    elif operation == "Invalid Values":
        show_invalid_values(df)
        
    elif operation == "Duplicate Detection and Removal":
        show_duplicates(df)

    elif operation == "Outlier Detection":
        show_outlier_detection(df)
        
    elif operation == "Multi-Response Handling":
        show_multi_response_handling(df)
        
    elif operation == "Final Cleaning Validation":
        show_cleaning_validation(df)

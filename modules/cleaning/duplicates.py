
import streamlit as st
import pandas as pd

def show_duplicates(df):

    st.subheader("Duplicate Detection and Removal")

    st.write(
        "Detect repeated records and select "
        "which duplicate rows to remove."
    )

    st.info(
        "It is recommended to standardize text, "
        "correct values and convert data types "
        "before detecting duplicates."
    )

    # 1. Select detection method
    detection_method = st.radio(
        "Duplicate detection method",
        [
            "All Columns",
            "Selected Columns"
        ]
    )

    if detection_method == "All Columns":

        selected_cols = df.columns.tolist()

    else:

        selected_cols = st.multiselect(
            "Select columns for duplicate detection",
            df.columns.tolist()
        )

        if not selected_cols:

            st.info("Select at least one column.")
            return

        st.warning(
            "Rows matching only the selected columns "
            "may represent different records. "
            "Review them carefully before removal."
        )

    # 2. Detect all rows involved in duplicates
    duplicate_mask = df.duplicated(
        subset=selected_cols,
        keep=False
    )

    duplicate_rows = df.loc[duplicate_mask]

    # 3. Count extra duplicate rows
    duplicate_count = df.duplicated(
        subset=selected_cols,
        keep="first"
    ).sum()

    duplicate_percentage = (
        duplicate_count / len(df) * 100
        if len(df) > 0 else 0
    )

    # 4. Display detection results
    st.markdown("### Duplicate Detection Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Rows",
        len(df)
    )

    col2.metric(
        "Extra Duplicate Rows",
        duplicate_count
    )

    col3.metric(
        "Rows Involved",
        duplicate_mask.sum()
    )

    col4.metric(
        "Duplicate Percentage",
        f"{duplicate_percentage:.2f}%"
    )

    if duplicate_count == 0:

        st.success("No duplicate rows detected.")
        return

    # 5. Display duplicated records
    with st.expander("View Duplicate Rows"):

        st.dataframe(duplicate_rows)

    # 6. Select removal strategy
    st.markdown("### Duplicate Removal Options")

    keep_option = st.selectbox(
        "Which duplicate occurrence should be kept?",
        [
            "Keep First",
            "Keep Last",
            "Remove All"
        ]
    )

    if keep_option == "Keep First":

        keep_value = "first"

    elif keep_option == "Keep Last":

        keep_value = "last"

    else:

        keep_value = False

        st.warning(
            "All occurrences of duplicated records "
            "will be removed."
        )

    # 7. Prepare temporary cleaned dataset
    cleaned_df = df.drop_duplicates(
        subset=selected_cols,
        keep=keep_value
    ).copy()

    removed_count = len(df) - len(cleaned_df)

    # 8. Preview removal
    st.markdown("### Removal Preview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rows Before",
        len(df)
    )

    col2.metric(
        "Rows to Remove",
        removed_count
    )

    col3.metric(
        "Rows After",
        len(cleaned_df)
    )

    # 9. Confirm removal
    confirm = st.checkbox(
        "I confirm the removal of these rows."
    )

    # 10. Apply changes
    if st.button(
        "Apply Duplicate Removal",
        disabled=not confirm
    ):

        cleaned_df = cleaned_df.reset_index(
            drop=True
        )

        st.session_state["df"] = cleaned_df

        st.rerun()
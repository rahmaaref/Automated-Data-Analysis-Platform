
import streamlit as st
import pandas as pd


def show_multi_response_handling(df):

    st.subheader("Multi-Response Handling")

    st.write(
        "Keep multiple answers in one cell or "
        "separate them into individual rows."
    )

    # 1. Identify text and categorical columns
    text_cols = df.select_dtypes(
        include=["object", "string", "category"]
    ).columns.tolist()

    if not text_cols:

        st.info("No text columns found.")
        return

    # 2. Select column
    selected_col = st.selectbox(
        "Select a multi-response column",
        text_cols
    )

    original = df[selected_col]

    # 3. Inspect original values
    st.markdown("### Original Column Inspection")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Rows", len(original))

    col2.metric("Unique Values", original.nunique())

    col3.metric("Missing Values", original.isnull().sum())

    with st.expander("Inspect Unique Values"):

        unique_summary = original.value_counts().reset_index()

        unique_summary.columns = [
            "Value",
            "Frequency"
        ]

        st.dataframe(unique_summary)

    # 4. Select separator
    separator = st.text_input(
        "Enter the response separator",
        value=";"
    )

    if separator.strip() == "":

        st.warning("Enter a valid separator.")
        return

    # 5. Select splitting options
    remove_spaces = st.checkbox(
        "Remove spaces around individual answers",
        value=True
    )

    remove_repeated = st.checkbox(
        "Remove repeated answers within each cell",
        value=True
    )

    # 6. Split individual cells
    def split_responses(value):

        if pd.isna(value):
            return [value]

        answers = str(value).split(separator)

        if remove_spaces:

            answers = [
                answer.strip()
                for answer in answers
            ]

        answers = [
            answer for answer in answers
            if answer.strip() != ""
        ]

        if remove_repeated:

            answers = list(dict.fromkeys(answers))

        if not answers:

            return [pd.NA]

        return answers

    split_values = original.astype("object").apply(split_responses)

    # 7. Inspect individual responses
    st.markdown("### Multi-Response Inspection")

    response_counts = split_values.apply(len)

    multi_response_count = (
        response_counts > 1
    ).sum()

    individual_answers = (
        split_values.explode().dropna()
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Multi-Response Rows",
        multi_response_count
    )

    col2.metric(
        "Individual Answers",
        len(individual_answers)
    )

    col3.metric(
        "Unique Answers",
        individual_answers.nunique()
    )

    with st.expander("Individual Answer Frequencies"):

        answer_summary = (
            individual_answers
            .value_counts()
            .reset_index()
        )

        answer_summary.columns = [
            "Answer",
            "Frequency"
        ]

        st.dataframe(answer_summary)

    # 8. Select handling method
    st.markdown("### Handling Method")

    method = st.radio(
        "Select a handling method",
        [
            "Keep Multi-Response Values",
            "Separate into Rows"
        ]
    )

    # 9. Keep original values
    if method == "Keep Multi-Response Values":

        st.success(
            "The original dataset structure "
            "will remain unchanged."
        )

        st.dataframe(df.head(20))

        return

    # 10. Separate responses into rows
    cleaned_df = df.copy()

    cleaned_df[selected_col] = split_values

    cleaned_df = cleaned_df.explode(
        selected_col,
        ignore_index=True
    )

    # 11. Preview dataset changes
    st.markdown("### Separation Preview")

    comparison = pd.DataFrame({

        "Metric": [
            "Total Rows",
            "Total Columns",
            "Missing Values in Selected Column"
        ],

        "Before": [
            len(df),
            df.shape[1],
            original.isnull().sum()
        ],

        "After": [
            len(cleaned_df),
            cleaned_df.shape[1],
            cleaned_df[selected_col].isnull().sum()
        ]
    })

    comparison["Change"] = (
        comparison["After"]
        - comparison["Before"]
    )

    st.dataframe(comparison)

    st.metric(
        "Additional Rows",
        len(cleaned_df) - len(df)
    )

    tab1, tab2 = st.tabs([
        "Before Separation",
        "After Separation"
    ])

    with tab1:

        st.dataframe(df.head(20))

    with tab2:

        st.dataframe(cleaned_df.head(20))

    # 12. Warn about repeated records
    st.warning(
        "Separating answers into rows repeats values "
        "from other columns. The resulting rows "
        "represent individual responses rather than "
        "necessarily unique respondents."
    )

    st.warning(
        "Separating multiple columns can multiply "
        "the number of rows and affect statistical "
        "analysis."
    )

    # 13. Confirm and apply
    confirm = st.checkbox(
        "I understand how separating responses "
        "affects the dataset."
    )

    if st.button(
        "Apply Multi-Response Separation",
        disabled=not confirm
    ):

        st.session_state["df"] = cleaned_df

        st.rerun()


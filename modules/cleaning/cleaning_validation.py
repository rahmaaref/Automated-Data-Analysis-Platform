
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def show_cleaning_validation(df):

    st.subheader("Final Cleaning Validation")

    st.write(
        "Compare the original dataset with "
        "the current cleaned dataset."
    )

    # 1. Retrieve the original dataset
    original_df = st.session_state["original_df"]

    # 2. Original dataset statistics
    original_rows = original_df.shape[0]
    original_cols = original_df.shape[1]
    original_cells = original_df.size

    original_missing = original_df.isnull().sum().sum()
    original_duplicates = original_df.duplicated().sum()

    # 3. Cleaned dataset statistics
    cleaned_rows = df.shape[0]
    cleaned_cols = df.shape[1]
    cleaned_cells = df.size

    cleaned_missing = df.isnull().sum().sum()
    cleaned_duplicates = df.duplicated().sum()

    # 4. Calculate missing percentages
    original_missing_pct = (
        original_missing / original_cells * 100
        if original_cells > 0 else 0
    )

    cleaned_missing_pct = (
        cleaned_missing / cleaned_cells * 100
        if cleaned_cells > 0 else 0
    )

    # 5. Cleaning summary
    st.markdown("### Cleaning Summary")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Net Row Change",
        f"{cleaned_rows - original_rows:+,}"
    )

    col2.metric(
        "Net Column Change",
        f"{cleaned_cols - original_cols:+,}"
    )

    col3.metric(
        "Net Missing Value Change",
        f"{cleaned_missing - original_missing:+,}"
    )

    col4.metric(
        "Net Duplicate Change",
        f"{cleaned_duplicates - original_duplicates:+,}"
    )

    st.caption(
        "Positive values indicate an increase. "
        "Negative values indicate a decrease."
    )

    # 6. Dataset comparison
    st.markdown("### Dataset Comparison")

    comparison = pd.DataFrame({

        "Metric": [
            "Total Rows",
            "Total Columns",
            "Total Cells",
            "Missing Values",
            "Missing Percentage (%)",
            "Duplicate Rows"
        ],

        "Before Cleaning": [
            original_rows,
            original_cols,
            original_cells,
            original_missing,
            original_missing_pct,
            original_duplicates
        ],

        "After Cleaning": [
            cleaned_rows,
            cleaned_cols,
            cleaned_cells,
            cleaned_missing,
            cleaned_missing_pct,
            cleaned_duplicates
        ]
    })

    comparison["Change"] = (
        comparison["After Cleaning"]
        - comparison["Before Cleaning"]
    )

    st.dataframe(comparison.round(2))

    # 7. Dataset structure changes
    st.markdown("### Dataset Structure Changes")

    if cleaned_rows > original_rows:

        st.warning(
            f"The current dataset contains "
            f"{cleaned_rows - original_rows:,} "
            "more rows than the original dataset. "
            "This may result from multi-response separation. "
            "Review the effect on statistical analysis."
        )

    elif cleaned_rows < original_rows:

        st.info(
            f"The current dataset contains "
            f"{original_rows - cleaned_rows:,} "
            "fewer rows than the original dataset."
        )

    else:

        st.info("No net change in the number of rows.")

    # 8. Before and after visualization
    st.markdown("### Before and After Visualization")

    plot_data = pd.DataFrame({

        "Metric": [
            "Missing Values",
            "Missing Values",
            "Duplicate Rows",
            "Duplicate Rows"
        ],

        "Dataset": [
            "Before Cleaning",
            "After Cleaning",
            "Before Cleaning",
            "After Cleaning"
        ],

        "Count": [
            original_missing,
            cleaned_missing,
            original_duplicates,
            cleaned_duplicates
        ]
    })

    fig, ax = plt.subplots(figsize=(9, 5))

    sns.barplot(
        data=plot_data,
        x="Metric",
        y="Count",
        hue="Dataset",
        palette=["steelblue", "seagreen"],
        ax=ax
    )

    ax.set_title("Data Cleaning Comparison")
    ax.set_ylabel("Count")
    ax.set_xlabel("")

    for container in ax.containers:

        ax.bar_label(
            container,
            padding=3,
            fmt="%.0f"
        )

    ax.margins(y=0.15)

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    # 9. Column-level comparison
    st.markdown("### Column-Level Comparison")

    common_cols = [
        col for col in original_df.columns
        if col in df.columns
    ]

    column_comparison = pd.DataFrame({

        "Column": common_cols,

        "Original Type": [
            str(original_df[col].dtype)
            for col in common_cols
        ],

        "Current Type": [
            str(df[col].dtype)
            for col in common_cols
        ],

        "Missing Before": [
            original_df[col].isnull().sum()
            for col in common_cols
        ],

        "Missing After": [
            df[col].isnull().sum()
            for col in common_cols
        ],

        "Unique Before": [
            original_df[col].nunique()
            for col in common_cols
        ],

        "Unique After": [
            df[col].nunique()
            for col in common_cols
        ]
    })

    st.dataframe(column_comparison)

    # 10. Data type changes
    st.markdown("### Data Type Changes")

    type_changes = column_comparison[
        column_comparison["Original Type"]
        != column_comparison["Current Type"]
    ]

    if type_changes.empty:

        st.info("No data type changes detected.")

    else:

        st.dataframe(
            type_changes[
                [
                    "Column",
                    "Original Type",
                    "Current Type"
                ]
            ]
        )

    # 11. Removed columns
    st.markdown("### Removed Columns")

    removed_cols = [
        col for col in original_df.columns
        if col not in df.columns
    ]

    if removed_cols:

        st.dataframe(
            pd.DataFrame({
                "Removed Column": removed_cols
            })
        )

    else:

        st.info("No columns were removed.")

    # 12. Added columns
    st.markdown("### Added Columns")

    added_cols = [
        col for col in df.columns
        if col not in original_df.columns
    ]

    if added_cols:

        st.dataframe(
            pd.DataFrame({
                "Added Column": added_cols
            })
        )

    else:

        st.info("No new columns were added.")

    # 13. Final validation results
    st.markdown("### Final Validation Results")

    if df.empty:

        st.error("The current dataset is empty.")

    else:

        st.success("The dataset contains records.")

    if cleaned_missing == 0:

        st.success("No missing values remain.")

    else:

        st.warning(
            f"{cleaned_missing:,} missing values remain. "
            "Review whether further handling is needed."
        )

    if cleaned_duplicates == 0:

        st.success("No exact duplicate rows remain.")

    else:

        st.warning(
            f"{cleaned_duplicates:,} exact duplicate "
            "rows remain. Review them before removal."
        )

    # 14. Final dataset preview
    st.markdown("### Final Dataset Preview")

    tab1, tab2 = st.tabs([
        "Original Dataset",
        "Cleaned Dataset"
    ])

    with tab1:

        st.dataframe(original_df.head(10))

    with tab2:

        st.dataframe(df.head(10))

    st.info(
        "Validation does not modify the dataset. "
        "Remaining missing values, unusual values, "
        "or repeated records may be intentional."
    )

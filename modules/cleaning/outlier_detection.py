
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def show_outlier_detection(df):

    st.subheader("Outlier Detection")

    st.write(
        "Detect potential outliers using the "
        "Interquartile Range (IQR) method."
    )

    st.info(
        "Outliers are not necessarily incorrect values. "
        "Review them before making cleaning decisions."
    )

    # 1. Identify numerical columns
    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric_cols:

        st.info("No numerical columns found.")
        return

    # 2. Select numerical column
    selected_col = st.selectbox(
        "Select a numerical column",
        numeric_cols
    )

    original = df[selected_col]

    # Exclude missing and infinite values
    values = original.replace(
        [np.inf, -np.inf],
        np.nan
    ).dropna()

    if len(values) < 4:

        st.warning(
            "Not enough valid numerical values "
            "for meaningful IQR analysis."
        )
        return

    st.write("Data Type:", str(original.dtype))

    # 3. Display descriptive statistics
    with st.expander("Descriptive Statistics"):

        st.dataframe(values.describe())

    # 4. Calculate quartiles
    Q1 = values.quantile(0.25)
    Q2 = values.quantile(0.50)
    Q3 = values.quantile(0.75)

    # 5. Calculate IQR
    IQR = Q3 - Q1

    # 6. Calculate outlier boundaries
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    # 7. Display IQR statistics
    st.markdown("### IQR Statistics")

    statistics = pd.DataFrame({
        "Statistic": [
            "Q1 (25th Percentile)",
            "Q2 (Median)",
            "Q3 (75th Percentile)",
            "Interquartile Range",
            "Lower Bound",
            "Upper Bound"
        ],
        "Value": [
            Q1,
            Q2,
            Q3,
            IQR,
            lower_bound,
            upper_bound
        ]
    })

    st.dataframe(statistics.round(4))

    if IQR == 0:

        st.warning(
            "IQR is zero. Many values may be identical. "
            "Interpret the detected outliers carefully."
        )

    # 8. Detect outliers
    outlier_mask = (
        (values < lower_bound)
        | (values > upper_bound)
    )

    outliers = values[outlier_mask]

    outlier_count = len(outliers)

    outlier_percentage = (
        outlier_count / len(values) * 100
    )

    # 9. Display detection results
    st.markdown("### Outlier Detection Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Analyzed Values",
        len(values)
    )

    col2.metric(
        "Outliers",
        outlier_count
    )

    col3.metric(
        "Non-Outliers",
        len(values) - outlier_count
    )

    col4.metric(
        "Outlier Percentage",
        f"{outlier_percentage:.2f}%"
    )

    st.caption(
        f"Excluded missing or infinite values: "
        f"{len(original) - len(values)}"
    )

    # 10. Visualize using a boxplot
    st.markdown("### Boxplot")

    fig, ax = plt.subplots(figsize=(10, 4))

    sns.boxplot(
        x=values,
        color="steelblue",
        whis=1.5,
        ax=ax
    )

    ax.axvline(
        lower_bound,
        color="red",
        linestyle="--",
        label="Lower Bound"
    )

    ax.axvline(
        upper_bound,
        color="orange",
        linestyle="--",
        label="Upper Bound"
    )

    ax.set_title(
        f"Outlier Detection - {selected_col}"
    )

    ax.set_xlabel(selected_col)

    ax.legend()

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    # 11. Display detected outliers
    if outlier_count == 0:

        st.success("No outliers detected.")
        return

    st.markdown("### Detected Outliers")

    outlier_summary = (
        outliers.value_counts()
        .reset_index()
    )

    outlier_summary.columns = [
        "Outlier Value",
        "Frequency"
    ]

    outlier_summary = outlier_summary.sort_values(
        by="Outlier Value"
    )

    st.dataframe(outlier_summary)

    # 12. Display affected records
    with st.expander("View Rows Containing Outliers"):

        st.dataframe(
            df.loc[outliers.index]
        )

    st.info(
        "Detection completed. No values have been "
        "removed or modified."
    )


import streamlit as st
import pandas as pd
from io import BytesIO


def generate_report(df):

    overview = pd.DataFrame({
        "Property": [
            "Rows",
            "Columns",
            "Missing Values",
            "Duplicate Rows",
            "Numerical Columns",
            "Categorical Columns"
        ],
        "Value": [
            df.shape[0],
            df.shape[1],
            df.isna().sum().sum(),
            df.duplicated().sum(),
            len(df.select_dtypes(include="number").columns),
            len(df.select_dtypes(
                include=["object", "category", "string", "bool"]
            ).columns)
        ]
    })

    column_info = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isna().sum().values,
        "Unique Values": df.nunique().values
    })

    statistics = df.describe(include="all").round(2)

    report = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Data Analysis Report</title>

        <style>
            body {{
                font-family: Arial;
                margin: 30px;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                margin-bottom: 25px;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 8px;
                text-align: left;
            }}

            th {{
                background-color: #eeeeee;
            }}
        </style>
    </head>

    <body>

        <h1>Data Analysis Report</h1>

        <h2>Dataset Overview</h2>
        {overview.to_html(index=False)}

        <h2>Column Information</h2>
        {column_info.to_html(index=False)}

        <h2>Descriptive Statistics</h2>
        {statistics.to_html()}

        <h2>Dataset Preview</h2>
        {df.head(10).to_html(index=False)}

    </body>
    </html>
    """

    return report


def show_export(df):

    st.header("Export & Download")

    if df.empty:
        st.warning("The dataset is empty.")
        return

    st.write("Current Dataset")
    st.dataframe(df.head(10))

    # 1. CSV Export

    csv = df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="processed_dataset.csv",
        mime="text/csv"
    )

    # 2. Excel Export

    buffer = BytesIO()

    df.to_excel(
        buffer,
        index=False,
        engine="openpyxl"
    )

    st.download_button(
        label="Download Excel",
        data=buffer.getvalue(),
        file_name="processed_dataset.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    # 3. Analysis Report Export

    report = generate_report(df)

    st.download_button(
        label="Download Analysis Report",
        data=report.encode("utf-8"),
        file_name="analysis_report.html",
        mime="text/html"
    )

import streamlit as st
import pandas as pd
from io import BytesIO


def generate_report(df, quality_summary=None):

    overview = pd.DataFrame({
        "Metric": [
            "Total Rows",
            "Total Columns",
            "Missing Values",
            "Duplicate Rows",
            "Numerical Columns",
            "Categorical Columns"
        ],
        "Value": [
            df.shape[0],
            df.shape[1],
            df.isnull().sum().sum(),
            df.duplicated().sum(),
            len(df.select_dtypes(include="number").columns),
            len(df.select_dtypes(include=["object", "category", "string", "bool"]).columns)
        ]
    })

    column_info = pd.DataFrame({
        "Data Type": df.dtypes.astype(str),
        "Missing Values": df.isnull().sum(),
        "Unique Values": df.nunique()
    })

    statistics = df.describe(include="all").round(2)

    quality_html = ""

    if quality_summary is not None:
        quality_html = (
            "<h2>Column Quality Summary</h2>"
            + quality_summary.to_html()
        )

    report_title = (
        "Automatic Data Quality Report"
        if quality_summary is not None
        else "Data Analysis Report"
    )

    report = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>{report_title}</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 30px;
            }}

            h1, h2 {{
                color: #243447;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                margin-bottom: 25px;
            }}

            th, td {{
                border: 1px solid #dddddd;
                padding: 8px;
                text-align: left;
            }}

            th {{
                background-color: #eeeeee;
            }}
        </style>
    </head>

    <body>

        <h1>{report_title}</h1>

        <h2>Dataset Overview</h2>
        {overview.to_html(index=False)}

        {quality_html}

        <h2>Column Information</h2>
        {column_info.to_html()}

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
        st.warning("No data available to export.")
        return

    st.subheader("Dataset Preview")
    st.dataframe(df.head(10))

    st.subheader("Download Dataset")

    # CSV Export
    csv_data = df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="Download CSV",
        data=csv_data,
        file_name="processed_dataset.csv",
        mime="text/csv"
    )

    # Excel Export
    excel_buffer = BytesIO()

    df.to_excel(
        excel_buffer,
        index=False,
        engine="openpyxl"
    )

    st.download_button(
        label="Download Excel",
        data=excel_buffer.getvalue(),
        file_name="processed_dataset.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    # HTML Report Export
    st.subheader("Download Analysis Report")

    st.download_button(
        label="Download HTML Report",
        data=generate_report(df),
        file_name="analysis_report.html",
        mime="text/html"
    )
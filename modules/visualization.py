
import streamlit as st

from modules.charts.histogram import show_histogram
from modules.charts.bar_chart import show_bar_chart
from modules.charts.pie_chart import show_pie_chart
from modules.charts.box_plot import show_box_plot
from modules.charts.scatter_plot import show_scatter_plot
from modules.charts.line_chart import show_line_chart
from modules.charts.correlation_heatmap import show_correlation_heatmap


def show_visualization(df):

    st.header("Data Visualization")

    if df.empty:
        st.warning("The dataset is empty.")
        return

    chart_type = st.radio(
        "Choose a chart",
        [
            "Histogram",
            "Bar Chart",
            "Pie Chart",
            "Box Plot",
            "Scatter Plot",
            "Line Chart",
            "Correlation Heatmap"
        ],
        horizontal=True
    )

    if chart_type == "Histogram":
        show_histogram(df)

    elif chart_type == "Bar Chart":
        show_bar_chart(df)

    elif chart_type == "Pie Chart":
        show_pie_chart(df)

    elif chart_type == "Box Plot":
        show_box_plot(df)

    elif chart_type == "Scatter Plot":
        show_scatter_plot(df)

    elif chart_type == "Line Chart":
        show_line_chart(df)

    elif chart_type == "Correlation Heatmap":
        show_correlation_heatmap(df)

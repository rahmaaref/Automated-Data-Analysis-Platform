
import streamlit as st
from io import BytesIO


def download_chart(fig, filename):

    buffer = BytesIO()

    fig.savefig(
        buffer,
        format="png",
        dpi=300,
        bbox_inches="tight"
    )

    st.download_button(
        label="Download Chart",
        data=buffer.getvalue(),
        file_name=f"{filename}.png",
        mime="image/png"
    )

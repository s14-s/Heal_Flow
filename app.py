import streamlit as st

from dashboard.components.navbar import navbar

from dashboard.pages import (
    home,
    live_demo,
    logs,
    memory,
    settings
)

st.set_page_config(
    page_title="HealFlow",
    page_icon="🩹",
    layout="wide"
)

with open("dashboard/assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

page = navbar()

if page == "Dashboard":
    home.show()

elif page == "Live Demo":
    live_demo.show()

elif page == "Logs":
    logs.show()

elif page == "Memory":
    memory.show()

elif page == "Settings":
    settings.show()
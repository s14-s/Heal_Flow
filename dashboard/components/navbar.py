import streamlit as st

def navbar():

    return st.sidebar.radio(
        "Navigation",
        [
            "Dashboard",
            "Live Demo",
            "Logs",
            "Memory",
            "Settings"
        ]
    )
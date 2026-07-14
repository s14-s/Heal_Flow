import streamlit as st

def show():

    st.title("⚙️ Settings")

    st.slider("Similarity Threshold", 50, 100, 70)

    st.selectbox(
        "Browser",
        ["Chrome", "Edge", "Firefox"]
    )
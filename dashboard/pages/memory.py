import streamlit as st
import json
import os


def show():

    st.title("🧠 Memory")

    if st.button("🔄 Refresh"):
        st.rerun()

    if os.path.exists("memory.json"):

        with open("memory.json") as f:
            st.json(json.load(f))

    else:
        st.warning("No memory found.")
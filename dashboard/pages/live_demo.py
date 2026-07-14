import streamlit as st
import subprocess


def show():

    st.title("▶️ Live Demo")

    st.write("Click the button below to run the HealFlow demo.")

    if st.button("🚀 Run Demo"):

        with st.spinner("Running HealFlow..."):

            result = subprocess.run(
                ["python", "examples/login_demo.py"],
                capture_output=True,
                text=True
            )

        st.subheader("Console Output")

        if result.stdout:
            st.code(result.stdout)

        if result.stderr:
            st.error(result.stderr)
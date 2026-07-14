import streamlit as st


def metric_cards():

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Recovery Rate", "96%", "+2%")

    with col2:
        st.metric("Elements Healed", "24")

    with col3:
        st.metric("Average Time", "0.18 sec")

    with col4:
        st.metric("Confidence", "94%")
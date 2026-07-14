import streamlit as st
from dashboard.components.cards import metric_cards

def show():

    st.title("🏠 Dashboard")

    metric_cards()

    st.divider()

    st.subheader("Recent Recoveries")

    st.dataframe(
        [
            {
                "Original": "login-btn",
                "Recovered": "btn-primary",
                "Confidence": "94%",
                "Status": "✅"
            }
        ],
        use_container_width=True
    )
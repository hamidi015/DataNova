import streamlit as st

def show_customer_dashboard(df):

    st.header("👥 Customer Dashboard")

    if "Age" in df.columns:
        st.metric(
            "Average Age",
            round(df["Age"].mean(), 1)
        )

    if "Country" in df.columns:
        st.metric(
            "Countries",
            df["Country"].nunique()
        )
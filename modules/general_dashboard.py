import streamlit as st

def show_general_dashboard(df):

    st.header("📊 General Dashboard")

    st.success(
        "General Dataset Dashboard Loaded"
    )

    st.write(
        f"Rows: {len(df)}"
    )

    st.write(
        f"Columns: {len(df.columns)}"
    )
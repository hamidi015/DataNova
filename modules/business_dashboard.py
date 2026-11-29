import streamlit as st


def show_business_dashboard(df):

    st.header("🏢 Business Dashboard")

    st.success(
        "Business Analytics Dashboard Loaded"
    )

    st.write(
        f"Rows: {len(df)}"
    )

    st.write(
        f"Columns: {len(df.columns)}"
    )

    st.write(
        list(df.columns)
    )
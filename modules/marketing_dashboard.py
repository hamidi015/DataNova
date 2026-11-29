import streamlit as st

def show_marketing_dashboard(df):

    st.header("📢 Marketing Dashboard")

    st.success(
        "Marketing Analytics Dashboard Loaded"
    )

    st.write(
        f"Rows: {len(df)}"
    )

    st.write(
        f"Columns: {len(df.columns)}"
    )

    if "Campaign" in df.columns:
        st.write(
            f"Campaigns: {df['Campaign'].nunique()}"
        )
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

    if "Revenue" in df.columns:

        st.metric(
            "Revenue",
            df["Revenue"].sum()
        )

    if "Profit" in df.columns:

        st.metric(
            "Profit",
            df["Profit"].sum()
        )

    if (
        "Revenue" in df.columns
        and "Product" in df.columns
    ):

        best_product = df.loc[
            df["Revenue"].idxmax(),
            "Product"
        ]

        st.success(
            f"🏆 Best Product: {best_product}"
        )
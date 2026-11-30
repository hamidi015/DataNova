import streamlit as st
import plotly.express as px


def show_business_analytics(df):

    st.subheader("Dataset Share")

    numeric_columns = list(
        df.select_dtypes(include="number").columns
    )

    categorical_columns = list(
        df.select_dtypes(include="object").columns
    )

    if len(numeric_columns) > 0 and len(categorical_columns) > 0:

        pie_fig = px.pie(
            df,
            values=numeric_columns[0],
            names=categorical_columns[0],
            title="Dataset Distribution"
        )

        st.plotly_chart(
            pie_fig,
            key="dataset_share_chart"
        )

    else:

        st.info(
            "Dataset Share is not available for this dataset."
        )

    st.subheader("Dataset Trend Insight")

    if "Revenue" in df.columns:

        if df["Revenue"].iloc[0] > df["Revenue"].iloc[-1]:

            st.warning(
                "Revenue trend is decreasing."
            )

        else:

            st.success(
                "Revenue trend is increasing."
            )

        st.subheader("Revenue Trend Analysis")

        trend_fig = px.line(
            df,
            x="Product",
            y="Revenue",
            markers=True,
            title="Revenue Trend"
        )

        st.plotly_chart(
            trend_fig,
            key="analytics_revenue_trend"
        )

        st.subheader("Top Product Share")

        total_revenue = df["Revenue"].sum()

        top_share = (
            df["Revenue"].max()
            / total_revenue
        ) * 100

        best_product = df.loc[
            df["Revenue"].idxmax(),
            "Product"
        ]

        st.write(
            f"{best_product} contributes {top_share:.2f}% of total revenue."
        )

    else:

        st.info(
            "Revenue trend analysis is not available for this dataset."
        )
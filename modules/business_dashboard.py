import streamlit as st
import plotly.express as px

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
        
    st.subheader("Dataset Information")

    st.info(
        f"Dataset contains {len(df)} records and {df.shape[1]} columns."
    )

    st.success(
        f"Total Records: {len(df)} | Total Columns: {df.shape[1]}"
    )

    st.subheader("Dataset Insights")

    st.write(f"Rows: {df.shape[0]}")

    st.write(f"Columns: {df.shape[1]}")

    st.write(
        f"Total Cells: {df.shape[0] * df.shape[1]}"
    )

    st.write("Column Names:")

    st.write(list(df.columns))

    st.subheader("Data Quality Check")

    missing_values = df.isnull().sum().sum()

    st.write(
        f"Missing Values: {missing_values}"
    )

    if missing_values == 0:

        st.success(
            "Data Quality Score: 100%"
        )

    else:

        st.warning(
            "Data Quality Score: Needs Review"
        )
        
    st.subheader("Revenue Statistics")

    if "Revenue" in df.columns:

        st.write(
            f"Maximum Revenue: {df['Revenue'].max()}"
        )

        st.write(
            f"Minimum Revenue: {df['Revenue'].min()}"
        )

        st.write(
            f"Average Revenue: {df['Revenue'].mean():.2f}"
        )

    else:

        st.info(
            "Revenue statistics are not available for this dataset."
        )
        
    st.subheader("Profit Statistics")

    if "Profit" in df.columns:

        st.write(
            f"Maximum Profit: {df['Profit'].max()}"
        )

        st.write(
            f"Minimum Profit: {df['Profit'].min()}"
        )

        st.write(
            f"Average Profit: {df['Profit'].mean():.2f}"
        )

    else:

        st.info(
            "Profit statistics are not available for this dataset."
        )
    
    score = 100

    if "Revenue" in df.columns:

        revenue = df["Revenue"].sum()

    else:

        revenue = 0

    if "Profit" in df.columns:

        profit = df["Profit"].sum()

    else:

        profit = 0

    if revenue >= 2000 and profit >= 500:

        score = 100

    elif revenue >= 1000:

        score = 80

    else:

        score = 60

    st.subheader("Business Health Score")

    st.success(
        f"Business Health Score: {score}/100"
    )

    st.subheader("📋 Executive Summary")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Revenue",
            revenue
        )

    with col2:
        st.metric(
            "Profit",
            profit
        )

    with col3:
        st.metric(
            "Best Product",
            best_product
        )

    with col4:
        st.metric(
            "Health Score",
            score
        )
    
    st.subheader("Project Status")

    st.success(
        "✅ DataNova v8.8 Successfully Running"
    )

    st.subheader("Smart Business Insight")

    if profit > 500:

        st.success(
            "Business is performing well. Profit is above 500."
        )

    else:

        st.warning(
            "Business profit needs improvement."
        )

    st.subheader("Revenue Rating")

    if revenue >= 2000:

        st.success(
            "Excellent Revenue Performance"
        )

    else:

        st.warning(
            "Revenue Performance Needs Improvement"
        )

    st.subheader("Product Ranking")

    if "Revenue" in df.columns and "Product" in df.columns:

        ranking = df.sort_values(
            by="Revenue",
            ascending=False
        )

        st.dataframe(
            ranking[["Product", "Revenue"]]
        )

    else:

        st.info(
            "Product ranking is not available for this dataset."
        )
    
    st.subheader("Top 3 Business Insights")

    st.write(
        f"1. {best_product} is the best performing product."
    )

    st.write(
        f"2. Total revenue generated: {revenue}"
    )

    missing_values = df.isnull().sum().sum()

    st.write(
        f"3. Dataset contains {missing_values} missing values."
    )

    st.subheader("Dataset Share")

    st.info(
        "Dataset Share section will be moved later."
    )
import streamlit as st


def show_customer_dashboard(df):

    st.info("👥 Customer Analytics Module")

    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")

    st.subheader("👥 Customer Analytics")

    st.write("Column Names:")
    st.write(list(df.columns))

    if "Age" in df.columns:

        st.write(
            f"Average Age: {df['Age'].mean():.1f}"
        )

        st.write(
            f"Youngest Age: {df['Age'].min()}"
        )

        st.write(
            f"Oldest Age: {df['Age'].max()}"
        )

        average_age = df["Age"].mean()

        st.subheader("🤖 AI Customer Insight")

        if average_age < 35:

            st.success(
                "Customer base is relatively young. Focus on digital engagement and mobile-first strategies."
            )

        else:

            st.success(
                "Customer base is mature. Focus on loyalty programs and personalized services."
            )

    if "Country" in df.columns:

        st.write("Countries:")

        st.write(
            df["Country"].unique()
        )

        st.write(
            f"Countries Count: {df['Country'].nunique()}"
        )

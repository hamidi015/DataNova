def generate_insights(df):

    insights = []

    for column in df.columns:

        if df[column].dtype != "object":

            insights.append(
                f"{column}: Average = {round(df[column].mean(), 2)}"
            )

    return insights
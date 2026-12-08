def generate_insights(df):

    insights = []

    for column in df.select_dtypes(include="number").columns:

        insights.append(
            f"{column}: Average = {round(df[column].mean(), 2)}"
        )

    return insights
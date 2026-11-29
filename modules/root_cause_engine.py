def find_root_cause(df):

    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns

    if len(numeric_columns) == 0:
        return "No numeric data available."

    highest_column = (
        df[numeric_columns]
        .mean()
        .idxmax()
    )

    return (
        f"Highest impact metric detected: "
        f"{highest_column}"
    )
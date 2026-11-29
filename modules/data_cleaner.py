import pandas as pd


def clean_data(df):

    original_rows = len(df)

    df = df.drop_duplicates()

    df = df.dropna(how="all")

    cleaned_rows = len(df)

    removed_rows = original_rows - cleaned_rows

    return {
        "clean_df": df,
        "removed_rows": removed_rows,
        "data_quality_score": round(
            (cleaned_rows / original_rows) * 100,
            1
        )
    }
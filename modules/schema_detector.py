def detect_schema(df):

    columns = [col.lower() for col in df.columns]

    if "profit" in columns:
        return "Business Analytics"

    if "customer" in columns:
        return "Customer Analytics"

    if "campaign" in columns:
        return "Marketing Analytics"

    return "General Dataset"
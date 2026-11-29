def calculate_health_score(
    missing_values,
    total_profit_value,
    total_revenue,
    profit_margin
):

    score = 100

    if missing_values > 0:
        score -= 20

    if total_profit_value < 500:
        score -= 20

    if total_revenue < 2000:
        score -= 20

    if profit_margin < 20:
        score -= 20

    return score
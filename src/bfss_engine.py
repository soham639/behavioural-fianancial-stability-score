def normalize_inverse(value, maximum):
    if maximum == 0:
        return 100

    score = 100 - (value / maximum) * 100
    return max(0, min(100, score))


def calculate_bfss(row):
    spending_consistency = normalize_inverse(
        row["spending_std"],
        max(row["avg_spending"], 1)
    )

    income_stability = normalize_inverse(
        row["income_std"],
        max(row["avg_income"], 1)
    )

    transaction_regularity = normalize_inverse(
        row["transaction_std"],
        max(row["avg_transactions"], 1)
    )
    financial_discipline = max(
        0,
        min(100, 100 - (row["avg_spending_ratio"] * 100))
    )

    bfss = (
        0.25 * spending_consistency
        + 0.25 * income_stability
        + 0.25 * transaction_regularity
        + 0.25 * financial_discipline
    )

    return round(bfss, 2)


def generate_scores(feature_table):
    result = feature_table.copy()

    result["spending_consistency"] = result.apply(
        lambda row: normalize_inverse(
            row["spending_std"],
            max(row["avg_spending"], 1)
        ),
        axis=1
    )

    result["income_stability"] = result.apply(
        lambda row: normalize_inverse(
            row["income_std"],
            max(row["avg_income"], 1)
        ),
        axis=1
    )

    result["transaction_regularity"] = result.apply(
        lambda row: normalize_inverse(
            row["transaction_std"],
            max(row["avg_transactions"], 1)
        ),
        axis=1
    )
    result["financial_discipline"] = result["avg_spending_ratio"].apply(
    lambda ratio: max(0, min(100, 100 - (ratio * 100)))
    )

    result["bfss"] = result.apply(calculate_bfss, axis=1)

    return result
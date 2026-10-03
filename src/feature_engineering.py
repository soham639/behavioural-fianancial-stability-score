def create_user_features(transactions):
    credits = transactions[transactions["type"] == "CREDIT"]
    debits = transactions[transactions["type"] == "DEBIT"]

    monthly_income = (
        credits
        .groupby(["user_id", "month"])["amount"]
        .sum()
    )

    monthly_spending = (
        debits
        .groupby(["user_id", "month"])["amount"]
        .sum()
    )

    monthly_transaction_count = (
        transactions
        .groupby(["user_id", "month"])
        .size()
    )

    monthly_cash_flow = monthly_income.subtract(
        monthly_spending,
        fill_value=0
    )
    monthly_spending_ratio = (
    monthly_spending / monthly_income
    )

    features = {
        "avg_income": monthly_income.groupby("user_id").mean(),
        "income_std": monthly_income.groupby("user_id").std().fillna(0),

        "avg_spending": monthly_spending.groupby("user_id").mean(),
        "spending_std": monthly_spending.groupby("user_id").std().fillna(0),

        "avg_spending_ratio": monthly_spending_ratio.groupby("user_id").mean(),
        
        "avg_transactions": monthly_transaction_count.groupby("user_id").mean(),
        "transaction_std": monthly_transaction_count.groupby("user_id").std().fillna(0),

        "avg_cash_flow": monthly_cash_flow.groupby("user_id").mean(),
        "cash_flow_std": monthly_cash_flow.groupby("user_id").std().fillna(0),
    }

    feature_table = features["avg_income"].rename("avg_income").to_frame()
    for name, series in features.items():
        if name != "avg_income":
            feature_table[name] = series

    return feature_table.reset_index()
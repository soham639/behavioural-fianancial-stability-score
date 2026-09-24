import pandas as pd


def load_transactions(filepath):
    transactions = pd.read_csv(filepath)

    transactions["date"] = pd.to_datetime(transactions["date"])
    transactions["month"] = transactions["date"].dt.to_period("M")

    return transactions


def separate_transactions(transactions):
    credits = transactions[transactions["type"] == "CREDIT"]
    debits = transactions[transactions["type"] == "DEBIT"]

    return credits, debits
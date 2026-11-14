
import pandas as pd


def load_transactions(filepath):
    transactions = pd.read_csv(filepath)

    initial_rows = len(transactions)

    # 1. Validate required columns
    required_columns = [
        "transaction_id",
        "user_id",
        "date",
        "type",
        "amount",
        "category",
        "description"
    ]

    missing_columns = set(required_columns) - set(transactions.columns)

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # 2. Remove duplicate transaction IDs
    transactions = transactions.drop_duplicates(
        subset="transaction_id"
    )

    # 3. Remove rows missing essential values
    transactions = transactions.dropna(
        subset=["transaction_id", "user_id", "date", "type", "amount"]
    )

    # 4. Standardize transaction types
    transactions["type"] = (
        transactions["type"].astype(str).str.strip().str.upper()
    )

    # 5. Convert date and amount
    transactions["date"] = pd.to_datetime(
        transactions["date"], errors="coerce"
    )

    transactions["amount"] = pd.to_numeric(
        transactions["amount"], errors="coerce"
    )

    # 6. Remove invalid dates and amounts
    transactions = transactions.dropna(
        subset=["date", "amount"]
    )

    transactions = transactions[
        (transactions["amount"] > 0)
        & transactions["type"].isin(["CREDIT", "DEBIT"])
    ].copy()

    # 7. Create month column
    transactions["month"] = transactions["date"].dt.to_period("M")

    # 8. Display cleaning summary
    print("Initial rows:", initial_rows)
    print("Rows after cleaning:", len(transactions))
    print("Rows removed:", initial_rows - len(transactions))
    print("Missing values:\n", transactions.isnull().sum())

    return transactions


def separate_transactions(transactions):
    credits = transactions[transactions["type"] == "CREDIT"]
    debits = transactions[transactions["type"] == "DEBIT"]

    return credits, debits


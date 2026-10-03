from data_processing import load_transactions
from feature_engineering import create_user_features
from bfss_engine import generate_scores


DATA_PATH = "data/synthetic_transactions.csv"


def main():
    transactions = load_transactions(DATA_PATH)

    feature_table = create_user_features(transactions)
    print("\nFeature table columns:")
    print(feature_table.columns)

    print("\nFull Feature Table:")
    print(feature_table.to_string(index=False))
    results = generate_scores(feature_table)

    print("\nUser Feature Table:")
    print(feature_table)

    print("\nBFSS Results:")
    print(
        results[
            [
                "user_id",
                "spending_consistency",
                "income_stability",
                "transaction_regularity",
                "financial_discipline",
                "bfss"
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
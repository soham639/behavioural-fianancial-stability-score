import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.tree import export_text
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from src.data_processing import load_transactions
from src.feature_engineering import create_user_features
from src.bfss_engine import generate_scores


from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "synthetic_transactions.csv"

def get_all_assessments():
    transactions = load_transactions(DATA_PATH)

    feature_table = create_user_features(transactions)

    results = generate_scores(feature_table)

    results["behaviour_label"] = pd.cut(
        results["bfss"],
        bins=[-float("inf"), 65, 80, float("inf")],
        labels=["Unstable", "Moderate", "Stable"],
        right=False
    )

    return results

def get_user_assessment(user_id):
    results = get_all_assessments()

    user_result = results[
        results["user_id"] == user_id
    ]

    if user_result.empty:
        return None

    return user_result.iloc[0].to_dict()

def main():
    transactions = load_transactions(DATA_PATH)

    feature_table = create_user_features(transactions)
    
    numeric_features = feature_table.drop(columns=["user_id"])
    print("\nFeature Correlation:")
    print(numeric_features.corr().round(2))

    print("\nFeature Statistics:")
    print(feature_table.describe().round(2))

    print("\nMissing Values:")
    print(feature_table.isnull().sum())

    print("\nFeature table columns:")
    print(feature_table.columns)

    print("\nFull Feature Table:")
    print(feature_table.to_string(index=False))
    results = generate_scores(feature_table)
        # Create prototype behavioural labels
    results["behaviour_label"] = pd.cut(
        results["bfss"],
        bins=[-float("inf"), 65, 80, float("inf")],
        labels=["Unstable", "Moderate", "Stable"],
        right=False
    )

    print("\nBehavioural Label Distribution:")
    print(results["behaviour_label"].value_counts())
        # Prepare data for machine learning
    X = results[
        [
            "spending_consistency",
            "income_stability",
            "transaction_regularity",
            "financial_discipline"
        ]
    ]

    y = results["behaviour_label"]

    print("\nML Dataset Shape:")
    print("X:", X.shape)
    print("y:", y.shape)
       
    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Train using only the training data
    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(X_train, y_train)

    # Predict on unseen test data
    predictions = model.predict(X_test)

    print("\nTraining samples:", len(X_train))
    print("Testing samples:", len(X_test))
    print("\nActual test labels:")
    print(y_test.to_numpy())

    print("\nPredicted test labels:")
    print(predictions)

    
    # Evaluate model on test data
    accuracy = accuracy_score(y_test, predictions)

    print("\nTest Accuracy:", round(accuracy * 100, 2), "%")

    print("\nML Predictions:")
    print(predictions)

    # Compare actual and predicted labels
    comparison = pd.DataFrame({
        "Actual": y_test.to_numpy(),
        "Predicted": predictions
    })

    print("\nActual vs Predicted:")
    print(comparison)

    # Count correct predictions
    correct = (y_test.to_numpy() == predictions).sum()

    print("\nCorrect Predictions:")
    print(correct, "out of", len(y_test))

    # Generate confusion matrix
    labels = ["Stable", "Moderate", "Unstable"]

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=labels
    )

    print("\nConfusion Matrix:")
    print(cm)

  

    
    # Display learned decision rules
    print("\nDecision Tree Rules:")
    print(export_text(
        model,
    feature_names=list(X.columns)
     ))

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
    print("\nSingle User Assessment:")

    user = get_user_assessment("U001")

    print(user)

if __name__ == "__main__":
    main()
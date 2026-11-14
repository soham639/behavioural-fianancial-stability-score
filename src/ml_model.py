import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

from src.main import get_all_assessments

ML_FEATURES = [
    "spending_consistency",
    "income_stability",
    "transaction_regularity",
    "financial_discipline"
]


def train_bfss_model():

    results = get_all_assessments()

    X = results[ML_FEATURES]
    y = results["behaviour_label"]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Train Decision Tree
    model = DecisionTreeClassifier(
        max_depth=3,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    return model, round(accuracy * 100, 2)


def predict_new_user(features, model):

    input_data = pd.DataFrame(
        [{
            feature: features[feature]
            for feature in ML_FEATURES
        }]
    )

    prediction = model.predict(input_data)

    return str(prediction[0])
import pandas as pd
from pathlib import Path
from uuid import uuid4
from pydantic import BaseModel
from typing import List, Literal
from fastapi import HTTPException
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from src.ml_model import train_bfss_model, predict_new_user
from src.main import get_all_assessments, get_user_assessment

BASE_DIR = Path(__file__).resolve().parent
NEW_USERS_PATH = BASE_DIR / "data" / "new_user_transactions.csv"

class TransactionInput(BaseModel):
    date: str
    type: Literal["CREDIT", "DEBIT"]
    amount: float
    category: str = "Other"
    description: str = ""


class AssessmentInput(BaseModel):
    user_id: str
    transactions: List[TransactionInput]
app = FastAPI(
    title="BFSS API",
    description="Behavioural Financial Stability Score Assessment API",
    version="1.0.0"
)

# Allow the Streamlit frontend to communicate with this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://127.0.0.1:8501"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "BFSS API is running successfully!"
    }


@app.get("/assessment/{user_id}")
def assess_user(user_id: str):
    result = get_user_assessment(user_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail=f"User {user_id} not found"
        )

    return result


@app.get("/assessments")
def get_assessments():
    results = get_all_assessments()
    return results.to_dict(orient="records")

@app.post("/assess")
def assess_new_user(data: AssessmentInput):

    if not data.transactions:
        raise HTTPException(
            status_code=400,
            detail="At least one transaction is required"
        )

    # Convert submitted data into a DataFrame
    transactions = pd.DataFrame([
        {
            "transaction_id": str(uuid4()),
            "user_id": data.user_id,
            "date": transaction.date,
            "type": transaction.type,
            "amount": transaction.amount,
            "category": transaction.category,
            "description": transaction.description
        }
        for transaction in data.transactions
    ])

    transactions["date"] = pd.to_datetime(
        transactions["date"], errors="coerce"
    )

    if transactions["date"].isna().any():
        raise HTTPException(
            status_code=400,
            detail="Invalid transaction date"
        )

    if (transactions["amount"] <= 0).any():
        raise HTTPException(
            status_code=400,
            detail="Transaction amounts must be positive"
        )

    transactions["month"] = transactions["date"].dt.to_period("M")

    if transactions["month"].nunique() < 2:
        raise HTTPException(
            status_code=400,
            detail="Transactions from at least two months are required"
        )

    # Calculate assessment before saving
    from src.feature_engineering import create_user_features
    from src.bfss_engine import generate_scores

    features = create_user_features(transactions)
    results = generate_scores(features)
    # Generate behavioural category from BFSS score
    results["behaviour_label"] = pd.cut(
        results["bfss"],
        bins=[-float("inf"), 65, 80, float("inf")],
        labels=["Unstable", "Moderate", "Stable"],
        right=False
    )       
    # Train Decision Tree and predict the new user's behaviour
    model, ml_accuracy = train_bfss_model()

    assessment = results.iloc[0].to_dict()
    ml_prediction = predict_new_user(assessment, model)

    assessment["ml_prediction"] = ml_prediction
    assessment["ml_test_accuracy"] = ml_accuracy
    # Prepare transaction records for permanent storage
    saved_data = transactions.copy()
    saved_data["date"] = saved_data["date"].dt.strftime("%Y-%m-%d")
    saved_data = saved_data.drop(columns=["month"])

    # Append to CSV without changing original 25-user dataset
    NEW_USERS_PATH.parent.mkdir(parents=True, exist_ok=True)

    saved_data.to_csv(
        NEW_USERS_PATH,
        mode="a",
        header=not NEW_USERS_PATH.exists() or NEW_USERS_PATH.stat().st_size == 0,
        index=False
    )

    return assessment
# Behavioural Financial Stability Score (BFSS)

### A Behavioural Credit Assessment Framework Using UPI Transaction Behaviour

**Developed as part of the EDI Semester V Project at Vishwakarma Institute of Technology, Pune.**

---

## 1. Overview

The **Behavioural Financial Stability Score (BFSS)** is a behavioural financial assessment framework that analyses UPI transaction patterns to generate insights into an individual's financial stability.

The project explores how transaction-level behavioural information can complement traditional credit assessment methods, particularly for individuals with limited or no formal credit history.

The framework evaluates four behavioural indicators, combines them into a BFSS score, and classifies users into financial stability categories. An interactive Streamlit dashboard provides visualisation and explanation of the assessment results.

## 2. Problem Statement

Traditional credit scoring systems primarily depend on an individual's existing credit history and repayment behaviour.

This can create challenges when assessing individuals such as:

- Students and first-time borrowers
- Gig workers and freelancers
- Self-employed individuals
- Individuals with limited or no formal credit history

BFSS explores UPI transaction behaviour as an additional source of financial information to provide behavioural insights that may complement conventional credit assessment.

## 3. Project Objectives

- Analyse UPI transaction behaviour using Python.
- Develop meaningful behavioural financial indicators.
- Design a composite Behavioural Financial Stability Score.
- Implement machine learning-based behavioural classification.
- Provide explainable assessment results.
- Develop an interactive dashboard for financial behaviour analysis.
- Support the exploration of alternative financial assessment approaches.

## 4. Proposed Workflow

```text
             UPI Transactions
                    |
                    v
             Data Processing
                    |
                    v
            Feature Engineering
                    |
                    v
          Behavioural Indicators
                    |
                    v
               BFSS Scoring
                    |
                    v
          Decision Tree Classification
                    |
                    v
             Explainable Results
                    |
                    v
             Streamlit Dashboard
```

## 5. BFSS Methodology

The framework evaluates financial behaviour through four equally weighted indicators.

| Behavioural Indicator | Weight |
|---|---:|
| Spending Consistency | 25% |
| Income Stability | 25% |
| Transaction Regularity | 25% |
| Financial Discipline | 25% |

### BFSS Calculation

The composite score is calculated as:

```text
BFSS = 0.25 × Spending Consistency
     + 0.25 × Income Stability
     + 0.25 × Transaction Regularity
     + 0.25 × Financial Discipline
```

### BFSS Categories

| BFSS Score | Behavioural Category |
|---|---|
| Below 65 | Unstable |
| 65 to below 80 | Moderate |
| 80 and above | Stable |

These weights and thresholds are prototype methodology choices and are not externally validated credit-risk thresholds.

## 6. Machine Learning Model

The project implements a **Decision Tree Classifier** using Scikit-learn.

The model uses the four behavioural indicator scores as input features and predicts one of the three behavioural categories:

- Stable
- Moderate
- Unstable

The prototype uses a train-test split of 80:20 and a Decision Tree with a maximum depth of 3.

**Evaluation note:** The training labels are derived from the BFSS score thresholds. Therefore, the reported classification accuracy measures how well the model reproduces those rule-generated categories. It should not be interpreted as independently validated creditworthiness or repayment prediction.

## 7. System Architecture

The project follows a modular architecture consisting of a Streamlit frontend, FastAPI backend, and Python-based BFSS processing engine.

```text
       Streamlit Frontend
               |
               | HTTP / JSON
               v
          FastAPI Backend
               |
               v
         BFSS Processing
               |
       +-------+-------+
       |       |       |
       v       v       v
     Data   Feature   BFSS
   Processing Eng.   Scoring
               |
               v
       Decision Tree Model
               |
               v
       Assessment Response
               |
               v
       Streamlit Dashboard
```

### Main Technologies

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Pandas | Transaction data processing |
| NumPy | Numerical operations |
| Scikit-learn | Decision Tree classification |
| FastAPI | Backend REST API |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| Uvicorn | FastAPI application server |

## 8. Project Structure

```text
BFSS_Project/
│
├── api.py
├── README.md
│
├── data/
│   ├── generate_dataset.py
│   ├── new_user_transactions.csv
│   ├── sample_transactions.csv
│   ├── synthetic_transactions.csv
│   └── README.md
│
├── src/
│   ├── __init__.py
│   ├── bfss_engine.py
│   ├── data_analysis.py
│   ├── data_processing.py
│   ├── feature_engineering.py
│   ├── main.py
│   └── ml_model.py
│
└── frontend/
    ├── app.py
    ├── requirements.txt
    └── README.md
```

*The structure above describes the project modules and datasets. The dataset-generation script and individual CSV files should be retained according to their usage in the application.*

## 9. Dashboard Modules

The Streamlit application provides the following modules:

1. **Dashboard Overview:** Displays the overall BFSS assessment and behavioural indicators.
2. **New User Assessment:** Allows users to submit transaction data for a new assessment.
3. **Behavioural Analytics:** Presents transaction patterns and financial behaviour visualisations.
4. **Explainable Score:** Explains the contribution of the four behavioural indicators to the BFSS score.
5. **Score Simulator:** Allows users to explore how changes in indicator scores affect the composite BFSS.
6. **ML Benchmarks:** Displays the Decision Tree classification results and evaluation information.

## 10. API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend health check |
| GET | `/assessment/{user_id}` | Retrieves an individual user's assessment |
| GET | `/assessments` | Retrieves assessments for available users |
| POST | `/assess` | Submits new transactions and generates an assessment |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## 11. Installation and Execution

### Prerequisites

- Python 3.10 or later
- pip package manager
- Visual Studio Code or another Python IDE

### Step 1: Clone the Repository

```bash
git clone https://github.com/soham639/behavioural-financial-stability-score.git
```

Navigate into the project directory:

```bash
cd behavioural-financial-stability-score
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

Install the packages listed in the frontend requirements file:

```bash
pip install -r frontend/requirements.txt
```

Ensure the environment also contains all backend dependencies used by the project, including FastAPI and Uvicorn.

### Step 4: Start the Backend

Open the first terminal from the project root:

```bash
python -m uvicorn api:app --reload
```

Backend address:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 5: Start the Frontend

Open a second terminal from the project root and activate the virtual environment.

Run:

```bash
python -m streamlit run frontend/app.py
```

Frontend address:

```text
http://localhost:8501
```

**Important:** Both the FastAPI backend and Streamlit frontend must be running simultaneously.

## 12. Dataset

The project uses synthetic UPI-style transaction data for development and demonstration.

The transaction data includes fields such as:

- Transaction ID
- User ID
- Transaction date
- Transaction type (CREDIT/DEBIT)
- Transaction amount
- Category
- Description

The data processing pipeline prepares the transactions for feature engineering and behavioural assessment.

New-user submissions are stored separately in `new_user_transactions.csv`.

**Data limitation:** The prototype uses synthetic data and does not establish real-world predictive validity.

## 13. Current Implementation

The following components have been implemented:

- [x] Transaction data processing and cleaning
- [x] Multi-user, multi-month transaction dataset
- [x] Credit and debit transaction separation
- [x] Monthly income and expenditure aggregation
- [x] Net cash-flow calculation
- [x] Transaction frequency analysis
- [x] Behavioural feature engineering
- [x] User-level feature generation
- [x] Four behavioural indicators
- [x] Composite BFSS calculation
- [x] Stable, Moderate and Unstable classification
- [x] Decision Tree classification model
- [x] FastAPI backend and REST endpoints
- [x] Streamlit dashboard
- [x] Backend–frontend integration
- [x] New-user assessment functionality
- [x] New-user transaction persistence
- [x] Explainable scoring module
- [x] Score simulation module
- [x] ML evaluation dashboard
- [x] Technical project documentation

## 14. Limitations and Future Scope

### Current Limitations

- The prototype uses synthetic transaction data.
- The BFSS weights and classification thresholds are initial design choices.
- The Decision Tree model reproduces categories derived from BFSS thresholds.
- The framework has not been validated against real borrower repayment outcomes.
- UPI transaction behaviour alone cannot establish an individual's creditworthiness.

### Future Scope

- Evaluation using larger and representative datasets.
- Validation against independent financial outcome labels.
- Refinement of behavioural indicators and scoring methodology.
- Advanced model evaluation and comparison.
- Improved explainability techniques.
- Stronger data privacy and security mechanisms.
- Integration with additional financial data sources, subject to consent and applicable regulations.

## 15. BFSS and Traditional Credit Scoring

Traditional credit scoring systems use credit-history information, including repayment behaviour, credit utilisation, credit history length, and credit enquiries.

BFSS takes a complementary approach by analysing transaction-level financial behaviour.

The project aims to explore whether behavioural insights can provide additional information when traditional credit history is limited or unavailable. BFSS is not intended to replace established credit scoring systems.

## 16. Team Responsibilities

| Area | Responsibility |
|---|---|
| Business Logic & Backend | Data processing, feature engineering, BFSS scoring and ML |
| Frontend | Streamlit dashboard and score visualisation |
| Middleware | API development and frontend–backend communication |
| Research & Documentation | Literature review, references, technical documentation and research paper |

## 17. Project Goal

The goal of BFSS is to investigate whether UPI transaction behaviour can provide useful behavioural insights that complement traditional credit assessment, particularly for individuals with limited or no formal credit history.

The project demonstrates a prototype framework combining transaction analysis, behavioural scoring, machine learning classification, explainability and interactive visualisation.

---

**Project:** Behavioural Financial Stability Score (BFSS)  
**Institution:** Vishwakarma Institute of Technology, Pune  
**Academic Programme:** EDI – Semester V

**Repository:** https://github.com/soham639/behavioural-financial-stability-score


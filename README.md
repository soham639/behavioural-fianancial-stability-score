# Behavioural Financial Stability Score (BFSS)

## Overview

The Behavioural Financial Stability Score (BFSS) is a behavioural credit assessment framework that analyses UPI transaction behaviour to generate additional financial-stability insights.

The project is designed to complement traditional credit assessment by analysing behavioural patterns such as spending consistency, cash-flow stability, and transaction regularity.

## Problem Statement

Traditional credit scores such as CIBIL primarily rely on existing credit history and credit-related behaviour. This can provide limited information for individuals with little or no formal credit history.

BFSS explores UPI transaction behaviour as an additional source of behavioural information for credit assessment.

## Proposed Workflow

```text
UPI Transactions
       ↓
Data Processing
       ↓
Feature Engineering
       ↓
Behavioural Indicators
       ↓
BFSS Scoring
       ↓
Explainability
       ↓
Dashboard
```

## BFSS and Traditional Credit Scoring

CIBIL provides a credit score based on information from an individual's credit history, including payment behaviour, credit utilisation, credit history, and credit enquiries.

BFSS is designed as a complementary behavioural layer. Instead of replacing traditional credit scores, it analyses transaction-level financial behaviour from UPI data to provide additional insights, particularly for users with limited traditional credit history.

## Current Progress

* [x] GitHub repository and project structure
* [x] Transaction data schema
* [x] Multi-user, multi-month sample dataset
* [x] Python/pandas data analysis
* [x] Credit/debit transaction separation
* [x] Monthly income and spending aggregation
* [x] Net cash-flow calculation
* [x] Mean and standard deviation analysis
* [x] Transaction frequency analysis
* [x] Initial behavioural feature development
* [x] User-level feature table
* [x] Initial behavioural indicators
* [x] Backend processing structure
* [x] Initial BFSS scoring prototype
* [x] Frontend dashboard prototype
* [x] Literature review
* [x] Team responsibility division

### Remaining Work

* [ ] Backend refinement
* [ ] Middleware/API integration
* [ ] Backend–frontend integration
* [ ] BFSS methodology refinement
* [ ] Larger dataset preparation
* [ ] Exploratory data analysis
* [ ] Machine learning model
* [ ] Explainability module
* [ ] Testing and evaluation
* [ ] Final technical documentation
* [ ] Research paper

## Team Responsibilities

| Area                     | Responsibility                                                            |
| ------------------------ | ------------------------------------------------------------------------- |
| Business Logic & Backend | Feature engineering, BFSS scoring, data processing, ML and explainability |
| Frontend                 | Streamlit dashboard and score visualization                               |
| Middleware               | API layer and frontend–backend communication                              |
| Research & Documentation | Literature review, research gap, references, documentation and paper      |

## Development Roadmap

1. Data processing and transaction analysis
2. Behavioural feature engineering
3. BFSS scoring methodology
4. Backend development
5. Middleware/API development
6. Frontend dashboard
7. Machine learning and validation
8. Explainability
9. Integration and testing
10. Documentation and research paper

## Project Goal

The goal is to investigate whether UPI transaction behaviour can provide useful behavioural insights that complement traditional credit assessment, particularly for individuals with limited or no formal credit history.

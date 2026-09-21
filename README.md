# Behavioural Financial Stability Score (BFSS)

## Overview

**Behavioural Financial Stability Score (BFSS)** is a proposed behavioural credit assessment framework that explores UPI transaction behaviour as an additional source of financial behavioural information for individuals with limited or no traditional credit history.

The project focuses on behavioural indicators such as:

* Spending consistency
* Cash-flow stability
* Transaction regularity
* Financial discipline

The objective is to develop an explainable scoring framework that can potentially complement traditional credit assessment.

## Problem Statement

New-to-credit customers such as students, gig workers, self-employed individuals, and first-time borrowers may have limited traditional credit history. However, their UPI transactions contain behavioural information that can be analysed to understand financial patterns.

BFSS aims to transform these transaction patterns into measurable behavioural indicators for financial assessment.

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
Dashboard / Prototype
```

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
* [x] Literature review
* [x] Team responsibility division

### Currently Working On

* [ ] Consolidated user-level feature table
* [ ] Behavioural indicator formulation
* [ ] Initial BFSS scoring methodology
* [ ] Backend prototype
* [ ] Frontend prototype
* [ ] Middleware/API integration

## Team Responsibilities

| Area                         | Responsibility                                                 |
| ---------------------------- | -------------------------------------------------------------- |
| **Backend & Business Logic** | Data processing, feature engineering, BFSS, ML, explainability |
| **Frontend**                 | Dashboard and visualisation                                    |
| **Middleware**               | API and frontend-backend integration                           |
| **Research**                 | Literature review, research gap, documentation                 |

## Development Roadmap

| Phase                     |  Days |
| ------------------------- | ----: |
| Project Setup             |   1–2 |
| Data & Analysis           |   3–5 |
| Feature Engineering       |   6–9 |
| BFSS Logic                | 10–13 |
| EDA & Dataset Preparation | 14–17 |
| Machine Learning          | 18–21 |
| Explainability            | 22–24 |
| Prototype & Integration   | 25–27 |
| Testing & Evaluation      |    28 |
| Documentation             |    29 |
| Finalization              |    30 |

## Project Goal

To demonstrate how UPI transaction behaviour can be transformed into measurable and explainable financial behavioural indicators that may complement traditional credit assessment.

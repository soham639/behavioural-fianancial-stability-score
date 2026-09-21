# BFSS Research & Literature Review

## Overview

This folder contains the research and literature review work for the **Behavioural Financial Stability Score (BFSS)** project.

The purpose of the research is to study existing approaches to credit assessment, alternative credit scoring, financial transaction behaviour, behavioural indicators, and explainable financial assessment. The findings will be used to support the design and methodology of the proposed BFSS framework.

BFSS explores whether **UPI transaction behaviour** can provide measurable behavioural information that may complement traditional credit assessment, particularly for individuals with limited or no traditional credit history.

---

## Research Objectives

The research aims to:

* Understand traditional credit-scoring approaches and their limitations.
* Study the challenges faced by new-to-credit individuals.
* Explore alternative data and alternative credit assessment methods.
* Identify financial and transaction behaviours that can be measured from transaction data.
* Study existing approaches to analysing spending patterns, cash flow, and transaction regularity.
* Investigate explainable and interpretable approaches to financial scoring.
* Identify gaps in existing research that BFSS can address.
* Provide research-based justification for the behavioural indicators and scoring methodology used in BFSS.

---

## Research Areas

### 1. Traditional Credit Scoring

Research in this area focuses on:

* Traditional credit assessment
* Credit history and creditworthiness
* Conventional credit-scoring methods
* Limitations of traditional credit data
* Challenges for individuals with limited credit history

### 2. Alternative Credit Assessment

This area investigates:

* Alternative data for credit assessment
* Behavioural data
* Transaction-based assessment
* Financial inclusion
* Credit assessment for new-to-credit customers

### 3. Transaction Behaviour

This area focuses on behavioural patterns that may be derived from financial transactions, including:

* Spending patterns
* Spending consistency
* Cash-flow stability
* Income patterns
* Transaction frequency
* Transaction regularity
* Other measurable financial behaviours

These findings will help inform the feature-engineering stage of BFSS.

### 4. Explainable Financial Scoring

This area investigates:

* Explainable AI
* Interpretable machine-learning models
* Feature importance
* Explainable credit decisions
* Reason codes and behavioural explanations

The objective is to ensure that BFSS outputs can be understood rather than functioning as an unexplained numerical score.

---

## Literature Review Method

Research papers and relevant sources will be organized using a literature matrix.

Each source is evaluated based on:

| Category          | Description                                         |
| ----------------- | --------------------------------------------------- |
| Paper             | Title of the research paper                         |
| Year              | Publication year                                    |
| Authors           | Authors of the study                                |
| Problem           | Problem addressed by the research                   |
| Dataset / Data    | Type and source of data used                        |
| Features          | Important variables or behavioural indicators       |
| Method            | Statistical, machine-learning, or other methodology |
| Key Findings      | Main findings of the study                          |
| Limitations       | Limitations identified by the authors               |
| Relevance to BFSS | How the research relates to the BFSS project        |

The main literature matrix is maintained in: literature_review/literature_matrix.csv

---

## Research Gap

The literature review will be used to identify:

1. What existing credit-scoring approaches already address.
2. How alternative data has been used in financial assessment.
3. Which transaction behaviours have previously been studied.
4. How behavioural indicators have been converted into measurable features.
5. How explainability has been incorporated into financial scoring.
6. What limitations or unexplored areas remain.
7. Where the proposed BFSS framework can contribute.

The research gap will be documented separately in:research_gap/research_gap.md
---

## Research Structure

research/
│
├── README.md
│
├── literature_review/
│   ├── literature_matrix.csv
│   ├── papers/
│   └── summaries/
│
├── background/
│   ├── traditional_credit_scoring.md
│   ├── new_to_credit.md
│   ├── alternative_credit_assessment.md
│   └── behavioural_finance.md
│
├── transaction_behaviour/
│   ├── spending_patterns.md
│   ├── cash_flow_stability.md
│   └── transaction_regularity.md
│
├── explainability/
│   └── explainable_credit_scoring.md
│
├── research_gap/
│   └── research_gap.md
│
└── references/
    └── references.md


---

## Research Workflow

Identify Research Area
        ↓
Find Relevant Sources
        ↓
Screen for Relevance
        ↓
Add to Literature Matrix
        ↓
Read Relevant Sections
        ↓
Extract Findings & Limitations
        ↓
Compare Existing Approaches
        ↓
Identify Research Gap
        ↓
Support BFSS Methodology

---

## Connection to BFSS

The research findings will support the development of the BFSS pipeline:


UPI Transaction Data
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
Prototype / Dashboard


Research is therefore connected to specific project decisions wherever possible, rather than being treated as a separate collection of papers.

For example:

> Research on spending variability → informs Spending Consistency feature

> Research on income/cash-flow patterns → informs Cash-flow Stability feature

> Research on transaction frequency → informs Transaction Regularity feature

> Research on interpretable models → informs BFSS Explainability

---

## References

All sources used in the research are recorded with sufficient bibliographic information to allow them to be verified and cited later.

Primary references will be maintained in: references/references.md


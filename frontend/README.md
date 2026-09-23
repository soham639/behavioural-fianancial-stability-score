# BFFS Dashboard — UI Prototype

This UI is based on the project plan: UPI transaction data → data processing → behavioural features → BFSS → explainable assessment → API → dashboard.

### Included UI
- Dashboard / BFSS overview
- User selection
- Spending Consistency
- Cash-flow Stability
- Transaction Regularity
- Monthly income/spending analytics
- Behavioural insights
- Explainable score / reason codes
- BFSS simulator
- ML benchmark placeholder

The current CSV and scoring weights are demo placeholders. They are deliberately replaceable when the team confirms the final dataset and backend methodology.

Run:
```powershell
cd E:\BFFS_project_UI_v2
streamlit run app.py
```

For GitHub, keep:
- `src/backend/` — your BFSS/business logic
- `src/frontend/` — UI
- `src/integration/` — API/middleware
- `data/` — agreed project dataset

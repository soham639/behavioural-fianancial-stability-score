import pandas as pd

# Load transaction data
transactions = pd.read_csv("data/sample_transactions.csv")

# Inspect the data
print(transactions.head())
print("Shape:", transactions.shape)
print("Columns:", transactions.columns)

# Separate credit and debit transactions
credits = transactions[transactions["type"] == "CREDIT"]
debits = transactions[transactions["type"] == "DEBIT"]

# Calculate total income and spending
total_income = credits["amount"].sum()
total_spending = debits["amount"].sum()

# Calculate net cash flow
net_cash_flow = total_income - total_spending

print("Total income:", total_income)
print("Total spending:", total_spending)
print("Net cash flow:", net_cash_flow)
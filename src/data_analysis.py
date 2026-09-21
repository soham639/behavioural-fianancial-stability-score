import pandas as pd

# Load transaction data
transactions = pd.read_csv("data/sample_transactions.csv")

#convert date column to datetime 
transactions["date"]=pd.to_datetime(transactions["date"])

#create month column 
transactions["month"]=transactions["date"].dt.to_period("M")

#select debit transactions
debits = transactions[transactions["type"]=="DEBIT"]

#total spending by user 
spending_by_user = debits.groupby("user_id")["amount"].sum()

print("Total spending by user:")
print(spending_by_user)

#monthly spending by user
monthly_spending =(
    debits.groupby(["user_id","month"])["amount"].sum()

)
print("\nMonthly spending by user:")
print(monthly_spending)

#average
mean_spending=monthly_spending.groupby("user_id").mean()
#standard deviation
std_spending=monthly_spending.groupby("user_id").std()

print("\nAverage monthly spending:")
print(mean_spending)

print("\nStandard deviation of monthly spending")
print(std_spending)

#select credit transactions 
credits=transactions[transactions["type"] == "CREDIT"]

#monthly income by user
monthly_income=(
    credits.groupby(["user_id","month"])["amount"].sum())

print("\nMonthly income by user:")
print(monthly_income)

#monthly income
mean_income = monthly_income.groupby("user_id").mean()

print("\nAverage monthly income:")
print(mean_income)

#variation in income
std_income = monthly_income.groupby("user_id").std()


print("\nStandard deviation of monthly income:")
print(std_income)

#monthly cash flow
monthly_cash_flow=monthly_income.subtract(
    monthly_spending,fill_value=0
)

print("\nMonthly net cash flow:")
print(monthly_cash_flow)

#Monthly transaction count
monthly_transaction_count=(transactions.groupby(["user_id","month"]).size())

print("\nMonthly transaction count by user:")
print(monthly_transaction_count)

#average transaction count
mean_transaction_count=(monthly_transaction_count.groupby("user_id").mean())
print("\nAverage monthly transaction count:")
print(mean_transaction_count)

#variation in transaction frequency
std_transaction_count=(monthly_transaction_count.groupby("user_id").std())
print("\nStandard deviation of monthly transaction count:")
print(std_transaction_count)


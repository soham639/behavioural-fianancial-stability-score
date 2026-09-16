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
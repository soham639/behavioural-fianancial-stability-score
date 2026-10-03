import random
import pandas as pd

random.seed(42)

START_DATE = pd.Timestamp("2026-04-01")
MONTHS = 6

users = []

# 25 users across 5 behavioural groups
for i in range(1, 26):
    if i <= 5:
        group = "Stable"
    elif i <= 10:
        group = "High Spending"
    elif i <= 15:
        group = "Variable Income"
    elif i <= 20:
        group = "Irregular"
    else:
        group = "Mixed"

    users.append({
        "user_id": f"U{i:03d}",
        "group": group
    })


transactions = []
transaction_id = 1

for user in users:

    user_id = user["user_id"]
    group = user["group"]

    base_income = random.randint(20000, 40000)

    for month in range(MONTHS):

        month_start = START_DATE + pd.DateOffset(months=month)

        # -------------------------
        # Income behaviour
        # -------------------------

        if group == "Stable":
            income = base_income + random.randint(-500, 500)

        elif group == "High Spending":
            income = base_income + random.randint(-1500, 1500)

        elif group == "Variable Income":
            income = base_income + random.randint(-10000, 10000)

        elif group == "Irregular":
            income = base_income + random.randint(-7000, 7000)

        else:  # Mixed
            income = base_income + random.randint(-4000, 4000)

        income = max(income, 5000)

        transactions.append({
            "transaction_id": f"T{transaction_id:04d}",
            "user_id": user_id,
            "date": month_start + pd.Timedelta(days=random.randint(0, 2)),
            "type": "CREDIT",
            "amount": income,
            "category": "Salary",
            "description": "Monthly income"
        })

        transaction_id += 1

        # -------------------------
        # Spending behaviour
        # -------------------------

        if group == "Stable":
            spending_ratio = random.uniform(0.20, 0.30)
            transaction_count = random.randint(8, 12)

        elif group == "High Spending":
            spending_ratio = random.uniform(0.65, 0.90)
            transaction_count = random.randint(10, 18)

        elif group == "Variable Income":
            spending_ratio = random.uniform(0.25, 0.50)
            transaction_count = random.randint(8, 14)

        elif group == "Irregular":
            spending_ratio = random.uniform(0.20, 0.80)
            transaction_count = random.randint(3, 20)

        else:  # Mixed
            spending_ratio = random.uniform(0.35, 0.65)
            transaction_count = random.randint(6, 16)

        total_spending = income * spending_ratio

        # Divide monthly spending across transactions
        amounts = []

        for _ in range(transaction_count):
            amounts.append(random.uniform(0.5, 1.5))

        total_weight = sum(amounts)

        for weight in amounts:

            amount = round(
                total_spending * weight / total_weight,
                2
            )

            categories = ["Food", "Shopping", "Bills", "Travel", "Entertainment"]

            category = random.choice(categories)

            date_offset = random.randint(3, 27)

            transactions.append({
                "transaction_id": f"T{transaction_id:04d}",
                "user_id": user_id,
                "date": month_start + pd.Timedelta(days=date_offset),
                "type": "DEBIT",
                "amount": amount,
                "category": category,
                "description": f"{category} expense"
            })

            transaction_id += 1


df = pd.DataFrame(transactions)

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values(
    ["user_id", "date"]
).reset_index(drop=True)

df.to_csv(
    "data/synthetic_transactions.csv",
    index=False
)

print("Dataset generated successfully.")
print("Users:", df["user_id"].nunique())
print("Transactions:", len(df))
print("\nBehavioural groups:")
print(df[["user_id"]].drop_duplicates().shape)

print("\nTransaction distribution:")
print(df["type"].value_counts())

print("\nSaved to: data/synthetic_transactions.csv")
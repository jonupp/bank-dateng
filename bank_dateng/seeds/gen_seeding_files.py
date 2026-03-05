import random
from datetime import datetime, timedelta

import pandas as pd
from faker import Faker

fake = Faker()

# -----------------------
# Configuration
# -----------------------

NUM_CUSTOMERS = 100
NUM_ACCOUNTS = 250
NUM_TRANSACTIONS = 5_000
NUM_BRANCHES = 5

recent_transaction_ratio = 0.1

today = datetime.now()

# -----------------------
# Branches
# -----------------------

branches = []

for i in range(1, NUM_BRANCHES + 1):
    fake_city = fake.city()
    branches.append(
        {
            "branch_id": i,
            "branch_name": f"{fake_city} Branch",
            "city": fake_city,
            "country": fake.country(),
            "opened_date": fake.date_between(start_date="-10y", end_date="-1y"),
        }
    )

branches_df = pd.DataFrame(branches)
branches_df.to_csv("branches.csv", index=False)

# -----------------------
# Customers
# -----------------------

customers = []

for i in range(1, NUM_CUSTOMERS + 1):
    first = fake.first_name()
    last = fake.last_name()

    patterns = [
        f"{first}.{last}",
        f"{first}{last}",
        f"{first[0]}{last}",
        f"{first}.{last}{random.randint(1, 99)}",
    ]

    username = random.choice(patterns).lower()
    email = f"{username}@{fake.free_email_domain()}"

    customers.append(
        {
            "customer_id": i,
            "first_name": first,
            "last_name": last,
            "email": email,
            "phone": fake.phone_number(),
            "created_at": fake.date_between(start_date="-2y", end_date="-6m"),
        }
    )

customers_df = pd.DataFrame(customers)
customers_df.to_csv("customers.csv", index=False)

# -----------------------
# Accounts
# -----------------------

account_types = ["checking", "savings"]

accounts = []

for i in range(1, NUM_ACCOUNTS + 1):
    accounts.append(
        {
            "account_id": 1000 + i,
            "customer_id": random.randint(1, NUM_CUSTOMERS),
            "branch_id": random.randint(1, NUM_BRANCHES),
            "account_type": random.choice(account_types),
            "balance": round(random.uniform(100, 20000), 2),
            "opened_date": fake.date_between(start_date="-2y", end_date="-3m"),
            "status": "active",
        }
    )

accounts_df = pd.DataFrame(accounts)
accounts_df.to_csv("accounts.csv", index=False)

account_ids = accounts_df["account_id"].tolist()

# -----------------------
# Transaction Date Logic
# -----------------------


def generate_transaction_date():
    if random.random() < recent_transaction_ratio:
        return today - timedelta(days=random.randint(0, 6))
    else:
        return today - timedelta(days=random.randint(7, 730))


# -----------------------
# Transactions
# -----------------------

transactions = []

for i in range(1, NUM_TRANSACTIONS + 1):
    transactions.append(
        {
            "transaction_id": 5000 + i,
            "account_id": random.choice(account_ids),
            "transaction_type": random.choice(["deposit", "withdrawal"]),
            "amount": round(random.uniform(10, 5000), 2),
            "transaction_date": generate_transaction_date().date(),
            "description": fake.sentence(nb_words=3),
        }
    )

transactions_df = pd.DataFrame(transactions)
transactions_df.to_csv("transactions.csv", index=False)

print("Seed CSV files generated successfully.")

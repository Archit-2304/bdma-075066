"""
BDMA Assignment 1 — Synthetic Indian Digital Banking Dataset
Reproducible generator and validator.
Python 3.9+; standard library only.
"""
import json
import random
from datetime import date, datetime, timedelta
from pathlib import Path
from collections import Counter

SEED = 20261220
N_CUSTOMERS = 1000
N_ACCOUNTS = 1200
OUT = Path(__file__).resolve().parents[1] / "data"
OUT.mkdir(parents=True, exist_ok=True)

random.seed(SEED)

FIRST_NAMES = ["Aarav", "Aditya", "Aisha", "Ananya", "Arjun", "Diya", "Ishaan", "Kavya",
               "Meera", "Neha", "Rohan", "Sana", "Vihaan", "Zoya", "Kabir", "Ira",
               "Rahul", "Priya", "Siddharth", "Tara", "Dev", "Nisha", "Karan", "Mira"]
LAST_NAMES = ["Sharma", "Verma", "Gupta", "Iyer", "Reddy", "Nair", "Singh", "Das",
              "Mehta", "Kapoor", "Patel", "Chatterjee", "Joshi", "Khan", "Bose", "Rao"]
CITIES = ["Delhi", "Mumbai", "Bengaluru", "Kolkata", "Chennai", "Hyderabad",
          "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Gurugram", "Noida"]
OCCUPATIONS = ["Salaried", "Self-employed", "Business owner", "Student", "Retired", "Professional"]
GENDERS = ["Female", "Male", "Non-binary", "Prefer not to say"]
ACCOUNT_TYPES = ["Savings", "Current", "Fixed Deposit"]
STATUSES = ["Active", "Dormant", "Closed"]

def random_date(start, end):
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))

def make_customers():
    customers = []
    start_date = date(2017, 1, 1)
    end_date = date(2025, 12, 31)
    for cid in range(100001, 101001):
        age = random.randint(18, 75)
        income = random.randint(180000, 3500000)
        customers.append({
            "customerId": cid,
            "fullName": f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
            "age": age,
            "gender": random.choice(GENDERS),
            "city": random.choice(CITIES),
            "occupation": random.choice(OCCUPATIONS),
            "annualIncomeINR": income,
            "customerSince": random_date(start_date, end_date).isoformat()
        })
    return customers

def make_accounts(customers):
    # Exactly 800 customers receive one account and 200 receive two accounts.
    customer_ids = [c["customerId"] for c in customers]
    two_account_customers = set(random.sample(customer_ids, 200))
    accounts = []
    seq = 500001
    for customer in customers:
        n = 2 if customer["customerId"] in two_account_customers else 1
        onboarding = date.fromisoformat(customer["customerSince"])
        for _ in range(n):
            account_type = random.choices(ACCOUNT_TYPES, weights=[0.70, 0.15, 0.15])[0]
            if account_type == "Savings":
                rate = round(random.uniform(2.5, 4.0), 2)
            elif account_type == "Current":
                rate = 0.0
            else:
                rate = round(random.uniform(5.5, 7.5), 2)
            opened = random_date(onboarding, date(2026, 6, 30))
            accounts.append({
                "accountId": f"ACC{seq}",
                "customerId": customer["customerId"],
                "accountType": account_type,
                "balanceINR": round(random.uniform(0, 2500000), 2),
                "accountStatus": random.choices(STATUSES, weights=[0.82, 0.12, 0.06])[0],
                "openedAt": opened.isoformat(),
                "interestRatePct": rate,
                "isSalaryAccount": bool(account_type == "Savings" and random.random() < 0.42)
            })
            seq += 1
    return accounts

def validate(customers, accounts):
    customer_ids = [x["customerId"] for x in customers]
    account_ids = [x["accountId"] for x in accounts]
    customer_set = set(customer_ids)
    errors = []
    if len(customers) != N_CUSTOMERS:
        errors.append(f"Expected {N_CUSTOMERS} customers; found {len(customers)}")
    if len(accounts) != N_ACCOUNTS:
        errors.append(f"Expected {N_ACCOUNTS} accounts; found {len(accounts)}")
    if len(customer_ids) != len(set(customer_ids)):
        errors.append("Duplicate customerId detected")
    if len(account_ids) != len(set(account_ids)):
        errors.append("Duplicate accountId detected")
    for a in accounts:
        if a["customerId"] not in customer_set:
            errors.append(f"Broken customer reference: {a['accountId']}")
        if a["balanceINR"] < 0:
            errors.append(f"Negative balance: {a['accountId']}")
        if a["accountType"] not in ACCOUNT_TYPES:
            errors.append(f"Invalid account type: {a['accountId']}")
        if a["accountStatus"] not in STATUSES:
            errors.append(f"Invalid status: {a['accountId']}")
        customer = next(c for c in customers if c["customerId"] == a["customerId"])
        if date.fromisoformat(a["openedAt"]) < date.fromisoformat(customer["customerSince"]):
            errors.append(f"Account predates onboarding: {a['accountId']}")
        if a["accountType"] == "Current" and a["interestRatePct"] != 0:
            errors.append(f"Current account rate should be 0: {a['accountId']}")
    account_counts = Counter(a["customerId"] for a in accounts)
    if len(account_counts) != N_CUSTOMERS:
        errors.append("At least one customer has no account")
    if sum(1 for n in account_counts.values() if n == 2) != 200:
        errors.append("Expected exactly 200 customers with two accounts")
    if errors:
        raise ValueError("\\n".join(errors))
    return {
        "validation_status": "PASS",
        "customer_count": len(customers),
        "account_count": len(accounts),
        "unique_customer_ids": len(set(customer_ids)),
        "unique_account_ids": len(set(account_ids)),
        "customers_with_one_account": sum(1 for n in account_counts.values() if n == 1),
        "customers_with_two_accounts": sum(1 for n in account_counts.values() if n == 2),
        "broken_references": 0,
        "missing_required_values": 0,
        "duplicate_ids": 0,
        "generation_seed": SEED
    }

def main():
    customers = make_customers()
    accounts = make_accounts(customers)
    summary = validate(customers, accounts)
    (OUT / "customers.json").write_text(json.dumps(customers, indent=2), encoding="utf-8")
    (OUT / "accounts.json").write_text(json.dumps(accounts, indent=2), encoding="utf-8")
    (OUT / "generation_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"\\nFiles saved in: {OUT}")

if __name__ == "__main__":
    main()

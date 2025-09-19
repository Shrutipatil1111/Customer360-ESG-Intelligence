import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()
np.random.seed(42)

def generate_transactions(n=5000, customer_pool=1000):
    categories = ["Electronics", "Groceries", "Fashion", "Health", "Travel", "Utilities"]
    payment_methods = ["Credit Card", "Debit Card", "UPI", "Wallet", "Net Banking"]

    transactions = []
    for i in range(n):
        cust_id = f"CUST{np.random.randint(1, customer_pool+1):05d}"
        amount = round(np.random.exponential(scale=300), 2)
        date = fake.date_between(start_date="-180d", end_date="today")
        category = np.random.choice(categories)
        payment = np.random.choice(payment_methods)
        freq_band = (
            "High" if amount > 500 else
            "Medium" if amount > 100 else
            "Low"
        )

        transactions.append({
            "transaction_id": f"TXN{i+1:06d}",
            "customer_id": cust_id,
            "transaction_date": date,
            "amount": amount,
            "product_category": category,
            "payment_method": payment,
            "frequency_band": freq_band
        })

    return pd.DataFrame(transactions)

if __name__ == "__main__":
    df = generate_transactions()
    df.to_csv("data/raw_csvs/transactions.csv", index=False)
    print("✅ transactions.csv generated.")

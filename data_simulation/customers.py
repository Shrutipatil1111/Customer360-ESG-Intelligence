import pandas as pd
import numpy as np
from faker import Faker
import os

fake = Faker()
np.random.seed(42)

def generate_customers(n=1000):
    customers = []
    for i in range(n):
        esg_score = round(np.random.uniform(0, 100), 2)
        risk_segment = (
            "Low" if esg_score > 70 else
            "Medium" if esg_score > 40 else
            "High"
        )
        customers.append({
            "customer_id": f"CUST{i+1:05d}",
            "name": fake.name(),
            "age": np.random.randint(18, 70),
            "gender": np.random.choice(["Male", "Female"]),
            "location": fake.city(),
            "esg_score": esg_score,
            "risk_segment": risk_segment
        })
    return pd.DataFrame(customers)


if __name__ == "__main__":
    df = generate_customers()
    os.makedirs("data/raw_csvs", exist_ok=True)  
    df.to_csv("data/raw_csvs/customers.csv", index=False)
    print("✅ customers.csv generated.")

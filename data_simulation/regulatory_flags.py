import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime
import random

fake = Faker()
np.random.seed(42)

def generate_regulatory_flags(n=1500, customer_pool=1000):
    flag_types = ["ESG Violation", "Fraud Alert", "KYC Issue", "Audit Trigger"]

    flags = []
    for i in range(n):
        cust_id = f"CUST{np.random.randint(1, customer_pool+1):05d}"
        timestamp = fake.date_time_between(start_date="-180d", end_date="now")
        f_type = np.random.choice(flag_types)
        severity = round(np.random.beta(a=2, b=5), 2)  # Skewed toward lower severity
        notes = fake.sentence(nb_words=10)

        flags.append({
            "flag_id": f"FLAG{i+1:06d}",
            "customer_id": cust_id,
            "flag_timestamp": timestamp,
            "flag_type": f_type,
            "severity_score": severity,
            "flag_notes": notes
        })

    return pd.DataFrame(flags)

if __name__ == "__main__":
    df = generate_regulatory_flags()
    df.to_csv("data/raw_csvs/regulatory_flags.csv", index=False)
    print("✅ regulatory_flags.csv generated.")

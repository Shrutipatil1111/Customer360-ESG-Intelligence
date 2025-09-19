import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()
np.random.seed(42)

def generate_campaign_responses(n=5000, customer_pool=1000, campaign_pool=200):
    response_types = ["Clicked", "Ignored", "Converted", "Unsubscribed"]

    responses = []
    for i in range(n):
        cust_id = f"CUST{np.random.randint(1, customer_pool+1):05d}"
        camp_id = f"CAMP{np.random.randint(1, campaign_pool+1):04d}"
        timestamp = fake.date_time_between(start_date="-180d", end_date="now")
        r_type = np.random.choice(response_types, p=[0.4, 0.3, 0.2, 0.1])
        score = round(np.random.normal(loc=0.7 if r_type == "Converted" else 0.3, scale=0.2), 2)
        score = max(min(score, 1.0), 0.0)

        responses.append({
            "response_id": f"RESP{i+1:06d}",
            "campaign_id": camp_id,
            "customer_id": cust_id,
            "response_timestamp": timestamp,
            "response_type": r_type,
            "response_score": score
        })

    return pd.DataFrame(responses)

if __name__ == "__main__":
    df = generate_campaign_responses()
    df.to_csv("data/raw_csvs/campaign_responses.csv", index=False)
    print("✅ campaign_responses.csv generated.")

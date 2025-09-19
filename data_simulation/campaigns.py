import pandas as pd
import numpy as np
from faker import Faker
from datetime import timedelta
import random

fake = Faker()
np.random.seed(42)

def generate_campaigns(n=200, product_pool=500):
    channels = ["Email", "SMS", "Social", "Web", "In-App"]
    segments = ["High Value", "New Customers", "ESG-Conscious", "Dormant", "All"]

    campaigns = []
    for i in range(n):
        name = f"{random.choice(['Spring', 'Summer', 'Fall', 'Winter'])} {fake.word().capitalize()} Campaign"
        start = fake.date_between(start_date="-180d", end_date="today")
        end = start + timedelta(days=random.randint(7, 30))
        channel = np.random.choice(channels)
        segment = np.random.choice(segments)
        product_ids = ",".join([f"PROD{np.random.randint(1, product_pool+1):05d}" for _ in range(random.randint(1, 5))])

        campaigns.append({
            "campaign_id": f"CAMP{i+1:04d}",
            "campaign_name": name,
            "start_date": start,
            "end_date": end,
            "channel": channel,
            "target_segment": segment,
            "product_ids": product_ids
        })

    return pd.DataFrame(campaigns)

if __name__ == "__main__":
    df = generate_campaigns()
    df.to_csv("data/raw_csvs/campaigns.csv", index=False)
    print("✅ campaigns.csv generated.")

import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime
import random

fake = Faker()
np.random.seed(42)

def generate_support_logs(n=3000, customer_pool=1000):
    issue_types = ["Billing", "Technical", "Service", "Feedback"]
    resolution_statuses = ["Open", "Resolved", "Escalated"]

    logs = []
    for i in range(n):
        cust_id = f"CUST{np.random.randint(1, customer_pool+1):05d}"
        timestamp = fake.date_time_between(start_date="-180d", end_date="now")
        issue = np.random.choice(issue_types)
        sentiment = round(np.random.normal(loc=0.2 if issue != "Feedback" else 0.6, scale=0.3), 2)
        sentiment = max(min(sentiment, 1.0), -1.0)  # Clamp between -1 and 1
        status = np.random.choice(resolution_statuses)

        logs.append({
            "log_id": f"LOG{i+1:06d}",
            "customer_id": cust_id,
            "log_timestamp": timestamp,
            "issue_type": issue,
            "sentiment_score": sentiment,
            "resolution_status": status
        })

    return pd.DataFrame(logs)

if __name__ == "__main__":
    df = generate_support_logs()
    df.to_csv("data/raw_csvs/support_logs.csv", index=False)
    print("✅ support_logs.csv generated.")

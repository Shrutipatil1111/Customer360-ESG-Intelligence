import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random
import os

fake = Faker()
np.random.seed(42)

def generate_web_activity(n=4000, customer_pool=1000):
    activity_types = ["Browse", "Search", "Click", "Purchase", "Abandon"]
    device_types = ["Mobile", "Desktop", "Tablet"]

    sessions = []
    for i in range(n):
        cust_id = f"CUST{np.random.randint(1, customer_pool+1):05d}"
        start_time = fake.date_time_between(start_date="-180d", end_date="now")
        duration = np.random.randint(30, 1800)  # 30 sec to 30 min
        activity = np.random.choice(activity_types)
        device = np.random.choice(device_types)

        sessions.append({
            "session_id": f"SESS{i+1:06d}",
            "customer_id": cust_id,
            "session_start": start_time,
            "session_duration": duration,
            "activity_type": activity,
            "device_type": device
        })

    return pd.DataFrame(sessions)

if __name__ == "__main__":
    df = generate_web_activity()
    os.makedirs("data/raw_csvs", exist_ok=True)
    df.to_csv("data/raw_csvs/web_activity.csv", index=False)
    print("✅ web_activity.csv generated.")

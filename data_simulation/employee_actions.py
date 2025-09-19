import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime
import random

fake = Faker()
np.random.seed(42)

def generate_employee_actions(n=3000, customer_pool=1000, employee_pool=200):
    action_types = ["Manual Override", "Escalation", "Outreach", "Compliance Trigger"]

    actions = []
    for i in range(n):
        emp_id = f"EMP{np.random.randint(1, employee_pool+1):04d}"
        cust_id = f"CUST{np.random.randint(1, customer_pool+1):05d}"
        timestamp = fake.date_time_between(start_date="-180d", end_date="now")
        a_type = np.random.choice(action_types)
        notes = fake.sentence(nb_words=8)

        actions.append({
            "action_id": f"ACT{i+1:06d}",
            "employee_id": emp_id,
            "customer_id": cust_id,
            "action_timestamp": timestamp,
            "action_type": a_type,
            "action_notes": notes
        })

    return pd.DataFrame(actions)

if __name__ == "__main__":
    df = generate_employee_actions()
    df.to_csv("data/raw_csvs/employee_actions.csv", index=False)
    print("✅ employee_actions.csv generated.")

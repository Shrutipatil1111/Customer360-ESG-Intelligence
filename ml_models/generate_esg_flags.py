import pandas as pd
import numpy as np
import os

# Load base customer IDs from CLTV dataset
base_ids = pd.read_csv("data/processed/cltv_scores.csv")["customer_id"].unique()

# Simulate ESG flags with 70% low risk, 30% high risk
customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, 1001)]
esg_df = pd.DataFrame({
    "customer_id": customer_ids,
    "esg_flag": np.random.choice([0, 1], size=1000, p=[0.7, 0.3])
})
esg_df.to_csv("ml_models/model_outputs/esg_flags.csv", index=False)


# Ensure output folder exists
os.makedirs("ml_models/model_outputs", exist_ok=True)

# Save to CSV
esg_df.to_csv("ml_models/model_outputs/esg_flags.csv", index=False)
print("✅ ESG flags generated and saved to model_outputs/esg_flags.csv")

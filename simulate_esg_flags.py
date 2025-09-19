import pandas as pd
import os

# Load existing flags
df = pd.read_csv("data/processed/regulatory_flags.csv")

# Create synthetic ESG flags
esg_flags = pd.DataFrame({
    "flag_id": [f"ESG{i}" for i in range(1, 16)],
    "customer_id": [101 + i for i in range(15)],
    "flag_timestamp": pd.to_datetime(["2025-08-01"] * 15),
    "flag_type": ["Environmental", "Social", "Governance"] * 5,
    "severity_score": [4.6, 3.2, 2.8, 4.8, 2.5, 3.9, 4.1, 2.8, 4.7, 3.3, 2.9, 3.0, 3.5, 4.2, 2.6],
    "flag_notes": ["Synthetic ESG flag"] * 15
})

# Preview class distribution
esg_flags["esg_risk_flag"] = esg_flags["severity_score"].apply(lambda x: 1 if x >= 4.0 else 0)
print("Class distribution:", esg_flags["esg_risk_flag"].value_counts())

# Append and save
df = pd.concat([df, esg_flags.drop(columns=["esg_risk_flag"])], ignore_index=True)
os.makedirs("data/processed", exist_ok=True)
df.to_csv("data/processed/regulatory_flags.csv", index=False)
print("✅ Synthetic ESG flags added.")

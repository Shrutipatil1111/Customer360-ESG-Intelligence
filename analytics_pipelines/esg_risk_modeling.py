import pandas as pd
import os

# Ensure output folder exists
os.makedirs("ml_models/model_outputs", exist_ok=True)

# Load regulatory flags
df = pd.read_csv("data/processed/regulatory_flags.csv")

# Filter ESG-related flags
df = df[df["flag_type"].isin(["Environmental", "Social", "Governance"])]

# Aggregate ESG score per customer
esg_profile = df.groupby("customer_id").agg({
    "severity_score": "mean"
}).reset_index()

esg_profile.rename(columns={"severity_score": "esg_score"}, inplace=True)

# Assign risk category
esg_profile["risk_category"] = esg_profile["esg_score"].apply(lambda x:
    "High Risk" if x >= 4.5 else
    "Moderate Risk" if x >= 3.5 else
    "Low Risk"
)

# Save output
esg_profile.to_csv("ml_models/model_outputs/esg_risk_profile.csv", index=False)

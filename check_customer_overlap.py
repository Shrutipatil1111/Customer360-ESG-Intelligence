import pandas as pd

# Load datasets
cltv = pd.read_csv("data/processed/cltv_scores.csv")
churn = pd.read_csv("data/processed/churn_features.csv")
esg = pd.read_csv("data/processed/esg_flags.csv")

# Get unique customer IDs from each file
cltv_ids = set(cltv["customer_id"])
churn_ids = set(churn["customer_id"])
esg_ids = set(esg["customer_id"])

# Find common customer IDs across all three
common_ids = cltv_ids & churn_ids & esg_ids

# Print results
print("✅ CLTV count:", len(cltv_ids))
print("✅ Churn count:", len(churn_ids))
print("✅ ESG count:", len(esg_ids))
print("✅ Common customer count across all files:", len(common_ids))

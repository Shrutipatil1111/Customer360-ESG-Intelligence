# cltv_modeling.py

import pandas as pd
from datetime import datetime

# Load transaction data
df = pd.read_csv("data/processed/transactions.csv")
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Reference date for tenure calculation
snapshot_date = df["transaction_date"].max() + pd.Timedelta(days=1)

# Aggregate CLTV features
cltv_features = df.groupby("customer_id").agg({
    "transaction_date": [
        lambda x: (snapshot_date - x.min()).days,  # Tenure
        lambda x: (snapshot_date - x.max()).days   # Recency
    ],
    "transaction_id": "count",                    # Frequency
    "amount": ["sum", "mean"]                     # Monetary
})

# Rename columns
cltv_features.columns = [
    "tenure_days",
    "recency_days",
    "txn_count",
    "total_spend",
    "avg_spend"
]
cltv_features = cltv_features.reset_index()

# Optional: Create CLTV proxy target
cltv_features["cltv_proxy"] = cltv_features["avg_spend"] * cltv_features["txn_count"] * (cltv_features["tenure_days"] / 30)

# Save output
cltv_features.to_csv("ml_models/model_outputs/cltv_features.csv", index=False)

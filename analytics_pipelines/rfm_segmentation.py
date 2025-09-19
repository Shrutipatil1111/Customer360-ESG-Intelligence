# rfm_segmentation.py

import pandas as pd
from datetime import datetime

# Load transactions
df = pd.read_csv("data/processed/transactions.csv")

# Convert date column
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Reference date for recency
snapshot_date = df["transaction_date"].max() + pd.Timedelta(days=1)

# Aggregate RFM metrics
rfm = df.groupby("customer_id").agg({
    "transaction_date": lambda x: (snapshot_date - x.max()).days,
    "transaction_id": "count",
    "amount": "sum"
}).reset_index()

rfm.columns = ["customer_id", "recency", "frequency", "monetary"]

# Score each metric (1–5 scale)
rfm["r_score"] = pd.qcut(rfm["recency"], 5, labels=[5, 4, 3, 2, 1])
rfm["f_score"] = pd.qcut(rfm["frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
rfm["m_score"] = pd.qcut(rfm["monetary"], 5, labels=[1, 2, 3, 4, 5])

# Combine into segment
rfm["rfm_segment"] = rfm["r_score"].astype(str) + rfm["f_score"].astype(str) + rfm["m_score"].astype(str)

# Optional: Tiering
rfm["rfm_tier"] = rfm["rfm_segment"].apply(lambda x: "Champions" if x >= "444" else "Others")

# Save output
rfm.to_csv("ml_models/model_outputs/rfm_scores.csv", index=False)

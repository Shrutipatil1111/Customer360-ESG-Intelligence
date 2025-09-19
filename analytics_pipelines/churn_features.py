# churn_features.py

import pandas as pd
import os
os.makedirs("ml_models/model_outputs", exist_ok=True)


# Load transaction and support data
txns = pd.read_csv("data/processed/transactions.csv")
support = pd.read_csv("data/processed/support_logs.csv")

# Convert date columns

txns["transaction_date"] = pd.to_datetime(txns["transaction_date"])
support["log_timestamp"] = pd.to_datetime(support["log_timestamp"])

# Reference date
snapshot_date = txns["transaction_date"].max() + pd.Timedelta(days=1)

# Transaction-based features
txn_features = txns.groupby("customer_id").agg({
    "transaction_date": [lambda x: (snapshot_date - x.max()).days, "count"],
    "amount": ["sum", "mean"]
})

txn_features.columns = ["days_since_last_txn", "txn_count", "total_spend", "avg_spend"]
txn_features = txn_features.reset_index()

support["resolved"] = support["resolution_status"].apply(lambda x: 1 if x.lower() == "resolved" else 0)

support_features = support.groupby("customer_id").agg({
    "log_id": "count",
    "issue_type": lambda x: x.nunique(),
    "sentiment_score": "mean",
    "resolved": "mean"
}).reset_index()

support_features.columns = [
    "customer_id",
    "support_ticket_count",
    "unique_issue_types",
    "avg_sentiment_score",
    "resolution_rate"
]


# Merge features
churn_df = pd.merge(txn_features, support_features, on="customer_id", how="left").fillna(0)

# Optional: Create churn flag for training (e.g. inactive > 90 days)
churn_df["churn_flag"] = churn_df["days_since_last_txn"].apply(lambda x: 1 if x > 90 else 0)

# Save output
churn_df.to_csv("ml_models/model_outputs/churn_features.csv", index=False)


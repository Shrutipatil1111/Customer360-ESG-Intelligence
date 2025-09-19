import pandas as pd
import numpy as np
import os

# Ensure output folders exist
os.makedirs("data/processed", exist_ok=True)
os.makedirs("ml_models/model_outputs", exist_ok=True)

# Step 1: Create 1,000 consistent customer IDs
customer_ids = [f"CUST{str(i).zfill(5)}" for i in range(1, 1001)]
base_df = pd.DataFrame({"customer_id": customer_ids})

# Step 2: Generate CLTV Scores
cltv_df = base_df.copy()
cltv_df["cltv_score"] = np.random.randint(5000, 50000, size=1000)
cltv_df.to_csv("data/processed/cltv_scores.csv", index=False)
cltv_df.to_csv("ml_models/model_outputs/cltv_scores.csv", index=False)

# Step 3: Generate Churn Features
churn_df = base_df.copy()
churn_df["days_since_last_txn"] = np.random.randint(0, 365, size=1000)
churn_df["txn_count"] = np.random.randint(1, 50, size=1000)
churn_df["total_spend"] = np.random.randint(1000, 100000, size=1000)
churn_df["avg_spend"] = np.random.uniform(100, 5000, size=1000)
churn_df["support_ticket_count"] = np.random.randint(0, 10, size=1000)
churn_df["unique_issue_types"] = np.random.randint(1, 5, size=1000)
churn_df["avg_sentiment_score"] = np.random.uniform(-1, 1, size=1000)
churn_df["resolution_rate"] = np.random.uniform(0.5, 1.0, size=1000)
churn_df["churn_flag"] = churn_df["days_since_last_txn"].apply(lambda x: 1 if x > 90 else 0)
churn_df.to_csv("data/processed/churn_features.csv", index=False)
churn_df.to_csv("ml_models/model_outputs/churn_features.csv", index=False)

# Step 4: Generate ESG Flags
esg_df = base_df.copy()
esg_df["esg_score"] = np.random.uniform(2.0, 5.0, size=1000)
esg_df["esg_flag"] = np.random.choice(["Compliant", "Watchlist", "High Risk"], size=1000)
esg_df.to_csv("data/processed/esg_flags.csv", index=False)
esg_df.to_csv("ml_models/model_outputs/esg_flags.csv", index=False)

# Final Confirmation
print("✅ All datasets generated and aligned to 1,000 customers.")

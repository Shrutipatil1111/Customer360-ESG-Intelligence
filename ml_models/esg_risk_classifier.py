import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from train_utils import preprocess, split_data, evaluate_classification
import os

# Ensure output folder exists
os.makedirs("ml_models/model_outputs", exist_ok=True)

# Load ESG-related flags
df = pd.read_csv("data/processed/regulatory_flags.csv")
df = df[df["flag_type"].isin(["Environmental", "Social", "Governance"])]
print("Filtered ESG rows:", len(df))
print("Flag types:\n", df["flag_type"].value_counts())

# Aggregate ESG score per customer
esg_df = df.groupby("customer_id").agg({
    "severity_score": "mean"
}).reset_index()
print("Aggregated ESG customers:", len(esg_df))

# Rename and create binary target
esg_df.rename(columns={"severity_score": "esg_score"}, inplace=True)
esg_df["esg_risk_flag"] = esg_df["esg_score"].apply(lambda x: 1 if x >= 4.0 else 0)

# Preprocess features
X, y = preprocess(esg_df, target_col="esg_risk_flag", drop_cols=["customer_id"])

# Check for empty data
if len(X) == 0 or len(y) == 0:
    print("❌ No data available for training. Check ESG filtering or input file.")
    exit()

# Split and train model
X_train, X_test, y_train, y_test = split_data(X, y)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
metrics = evaluate_classification(y_test, y_pred)
print("✅ ESG Risk Classifier Metrics:", metrics)

# Standardize customer IDs to CUST00001 format
esg_df["customer_id"] = esg_df["customer_id"].apply(lambda x: f"CUST{int(x):05d}")

# Predict ESG flags for full dataset
esg_df["esg_flag"] = model.predict(X)

# Save predictions for dashboard
esg_df[["customer_id", "esg_flag"]].to_csv("ml_models/model_outputs/esg_flags.csv", index=False)
print("✅ ESG flags saved to ml_models/model_outputs/esg_flags.csv")

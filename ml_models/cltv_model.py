# cltv_model.py

import pandas as pd
from sklearn.linear_model import LinearRegression
from train_utils import preprocess, split_data, evaluate_regression

# Load transaction data
df = pd.read_csv("data/processed/transactions.csv")

# Convert date column
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Aggregate CLTV features
cltv = df.groupby("customer_id").agg({
"transaction_date": [lambda x: (x.max() - x.min()).days, "count"],
    "amount": ["sum", "mean"]
})

cltv.columns = ["tenure_days", "txn_count", "total_spend", "avg_spend"]
cltv = cltv.reset_index()

# Create target: estimated lifetime value
cltv["cltv_estimate"] = cltv["avg_spend"] * cltv["txn_count"] * (cltv["tenure_days"] / 30)

# Preprocess
X, y = preprocess(cltv, target_col="cltv_estimate", drop_cols=["customer_id"])
X_train, X_test, y_train, y_test = split_data(X, y)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
metrics = evaluate_regression(y_test, y_pred)
print("CLTV Model Metrics:", metrics)

# Save predictions
cltv["cltv_score"] = model.predict(X)
cltv[["customer_id", "cltv_score"]].to_csv("ml_models/model_outputs/cltv_scores.csv", index=False)

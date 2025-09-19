# churn_model.py

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from train_utils import preprocess, split_data, evaluate_classification

# Load features
df = pd.read_csv("data/processed/churn_features.csv")

# Preprocess
X, y = preprocess(df, target_col="churn_flag", drop_cols=["customer_id"])
X_train, X_test, y_train, y_test = split_data(X, y)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict and evaluate
y_pred = model.predict(X_test)
metrics = evaluate_classification(y_test, y_pred)
print("Churn Model Metrics:", metrics)

# Save predictions
df["churn_prediction"] = model.predict(X)
df[["customer_id", "churn_prediction"]].to_csv("ml_models/model_outputs/churn_predictions.csv", index=False)

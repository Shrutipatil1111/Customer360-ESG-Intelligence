import pandas as pd

# Load datasets
cltv = pd.read_csv("data/processed/cltv_scores.csv")
churn = pd.read_csv("data/processed/churn_features.csv")
esg = pd.read_csv("data/processed/esg_flags.csv")

# Define a function to check missing values
def check_missing(df, name):
    print(f"\n📊 Missing Data Report for {name}")
    print(df.isnull().sum())
    print("Total missing values:", df.isnull().sum().sum())

# Run checks
check_missing(cltv, "CLTV Scores")
check_missing(churn, "Churn Features")
check_missing(esg, "ESG Flags")

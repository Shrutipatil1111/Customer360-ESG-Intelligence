import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

# 🔐 Load environment variables
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# 🔧 Build DB URI from .env
DB_URI = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
RAW_PATH = "data/raw_csvs"

# 🔗 Connect
engine = create_engine(DB_URI)

def load_csv_to_db(file_name, table_name):
    file_path = os.path.join(RAW_PATH, file_name)
    df = pd.read_csv(file_path)
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"✅ Loaded {file_name} into {table_name}")

if __name__ == "__main__":
    csv_table_map = {
        "customers.csv": "raw_customers",
        "transactions.csv": "raw_transactions",
        "support_logs.csv": "raw_support_logs",
        "product_catalog.csv": "raw_product_catalog",
        "campaigns.csv": "raw_campaigns",
        "campaign_responses.csv": "raw_campaign_responses",
        "employee_actions.csv": "raw_employee_actions",
        "regulatory_flags.csv": "raw_regulatory_flags",
        "web_activity.csv": "raw_web_activity"
    }

    for csv, table in csv_table_map.items():
        load_csv_to_db(csv, table)


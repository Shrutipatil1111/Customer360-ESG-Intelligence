import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime
import random

fake = Faker()
np.random.seed(42)

def generate_product_catalog(n=500):
    categories = ["Electronics", "Apparel", "Home", "Financial Services"]
    esg_tags = ["Sustainable", "Ethical", "Recyclable", "None"]

    products = []
    for i in range(n):
        name = fake.word().capitalize() + " " + random.choice(["Pro", "Max", "Lite", "X", "Go", "Plus"])
        category = np.random.choice(categories)
        price = round(np.random.uniform(10, 1000), 2)
        launch_date = fake.date_between(start_date="-3y", end_date="today")
        esg = np.random.choice(esg_tags, p=[0.2, 0.2, 0.3, 0.3])

        products.append({
            "product_id": f"PROD{i+1:05d}",
            "product_name": name,
            "category": category,
            "price": price,
            "launch_date": launch_date,
            "esg_tag": esg
        })

    return pd.DataFrame(products)

if __name__ == "__main__":
    df = generate_product_catalog()
    df.to_csv("data/raw_csvs/product_catalog.csv", index=False)
    print("✅ product_catalog.csv generated.")

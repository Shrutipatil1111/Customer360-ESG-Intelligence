# utils.py

import pandas as pd

def load_csv(path, parse_dates=None):
    """Load a CSV with optional date parsing."""
    return pd.read_csv(path, parse_dates=parse_dates)

def clean_column_names(df):
    """Standardize column names to lowercase with underscores."""
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(" ", "_")
                  .str.replace("-", "_")
    )
    return df

def calculate_days_since(date_series, reference_date):
    """Calculate days since a given date."""
    return (reference_date - pd.to_datetime(date_series)).dt.days

def safe_merge(df1, df2, on="customer_id", how="left"):
    """Merge two dataframes with fillna for missing values."""
    return pd.merge(df1, df2, on=on, how=how).fillna(0)

def score_quantiles(series, q=5, ascending=True):
    """Score a series into quantile buckets."""
    labels = list(range(1, q + 1))
    if not ascending:
        labels.reverse()
    return pd.qcut(series.rank(method="first"), q, labels=labels)

import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/financial_transactions.csv")

def load_data() -> pd.DataFrame:
    """Load and parse the 100k-row financial dataset."""
    df = pd.read_csv(DATA_PATH, parse_dates=['date'])
    print(f"Loaded {len(df):,} transactions from {df['date'].min().date()} to {df['date'].max().date()}")
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean: drop NaN, fix amount."""
    original = len(df)
    df = df.dropna()
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    df = df.dropna(subset=['amount'])
    print(f"Cleaned: {original} → {len(df)}")
    return df
  
def summarize_by_type(df: pd.DataFrame) -> dict:
    """Total by type."""
    totals = df.groupby('type')['amount'].sum().round(2).to_dict()
    print("By type:", totals)
    return totals

def customer_report(df: pd.DataFrame, customer_id: int) -> dict:
    """Rich report for one customer."""
    cust = df[df['customer_id'] == customer_id]
    return {
        'total_spent': cust[cust['amount'] < 0]['amount'].sum().round(2),
        'total_received': cust[cust['amount'] > 0]['amount'].sum().round(2),
        'count': len(cust)
    }

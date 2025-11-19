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
    """Return summary for one customer — grouped by transaction type."""
    cust = df[df['customer_id'] == customer_id]
    
    if cust.empty:
        return {"error": f"Customer ID {customer_id} not found"}
    
    summary = cust.groupby('type')['amount'].sum().round(2).to_dict()
    for t in ['credit', 'debit', 'transfer']:
        summary.setdefault(t, 0.0)
    
    return summary

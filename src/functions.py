from typing import Dict, Any, Optional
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

# -------------------------
# User Story 6 - Payment Method Size Analysis
# -------------------------
def get_average_sales_by_payment_type(df: pd.DataFrame) -> Dict[str, float]:
    """
    Return average amount per transaction 'type' (credit, debit, transfer).
    """
    grouped = df.groupby("type")["amount"].mean().to_dict()
    result = {
        "credit": float(grouped.get("credit", 0.0)),
        "debit": float(grouped.get("debit", 0.0)),
        "transfer": float(grouped.get("transfer", 0.0)),
    }
    for k, v in grouped.items():
        if k not in result:
            result[k] = float(v)
    return result
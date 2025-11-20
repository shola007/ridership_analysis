import os 
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Dict, Any, Optional
from pathlib import Path

# DATA_PATH = Path("data/financial_transactions.csv")
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "financial_transactions.csv")

# User Story 1 & 2 - Load and Clean Data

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

# User Story 3 - Total Sales by Type

def summarize_by_type(df: pd.DataFrame) -> dict:
    """Total by ty
    git pe."""
    totals = df.groupby('type')['amount'].sum().round(2).to_dict()
    print("By type:", totals)
    return totals

# User Story 4 - Customer Report

def customer_report(df: pd.DataFrame, customer_id: int) -> dict:
    """Return summary for one customer — grouped by transaction type."""
    cust = df[df['customer_id'] == customer_id]
    
    if cust.empty:
        return {"error": f"Customer ID {customer_id} not found"}
    
    summary = cust.groupby('type')['amount'].sum().round(2).to_dict()
    for t in ['credit', 'debit', 'transfer']:
        summary.setdefault(t, 0.0)
    
    return summary


# User story 5 

OUTPUT_PATH = Path("output")
OUTPUT_PATH.mkdir(exist_ok=True)
sns.set_style("whitegrid")

def plot_monthly_trends(df: pd.DataFrame):
    """Beautiful monthly bar chart for 5-year trends."""
    if df.empty:
        raise ValueError("No data provided for plotting")
    
    df['month'] = df['date'].dt.to_period('M')
    monthly = df.groupby('month')['amount'].sum()
    
    # Find peak for insight
    peak_month = monthly.idxmax()
    print(f"Peak month: {peak_month} (${monthly.max():,.2f})")
    
    fig, ax = plt.subplots(figsize=(12,6))
    monthly.plot(kind='bar', ax=ax, color='skyblue', edgecolor='navy')
    ax.set_title('Monthly Transaction Volume (2018–2023)', fontsize=16, fontweight='bold')
    ax.set_ylabel('Amount ($)')
    ax.set_xlabel('Month')
    ax.tick_params(axis='x', rotation=45)
    plt.tight_layout()
    
    path = OUTPUT_PATH / "monthly_trends.png"
    fig.savefig(path, dpi=150, bbox_inches='tight')
    print(f"Saved: {path}")
    return fig


# User Story 6 - Payment Method Size Analysis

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

# User Story 7 - Top Customers Report

def get_top_customers(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """
    US#7: Identifies the top n customers by total sales amount.
    
    Satisfies Acceptance Criteria:
    - Returns exactly n customers (default 10).
    - Sorted by total amount (highest first).
    - Sums all payment types for each customer.
    """
    # Group by customer_id, sum ALL amounts, sort descending, and take top n
    top_customers = (
        df.groupby('customer_id')['amount']
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )
    
    # Rename columns to match requirements
    top_customers.columns = ['customer_id', 'total_sales']
    
    print(f"Identified top {n} customers by total sales.")
    return top_customers



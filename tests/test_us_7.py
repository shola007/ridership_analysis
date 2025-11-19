import os
import sys
# Fix import path so we can find 'src'
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.functions import load_data, clean_data, get_top_customers

def test_us_7_top_customers():
    # 1. Load and Clean Data
    df = clean_data(load_data())
    
    # 2. Call Function
    top_10 = get_top_customers(df, n=10)
    
    # 3. Verification (Acceptance Criteria)
    
    # AC: Output contains exactly 10 customers
    assert len(top_10) == 10, "Failed: Did not return exactly 10 customers"
    
    # AC: Output shows customer_id and total amount
    assert 'customer_id' in top_10.columns
    assert 'total_sales' in top_10.columns
    
    # AC: Customers are sorted by total sales amount (highest first)
    first = top_10.iloc[0]['total_sales']
    second = top_10.iloc[1]['total_sales']
    assert first >= second, "Failed: List is not sorted descending"
    
    # AC: Total amount is the sum of all payment types
    # Let's manually check the winner to be sure
    winner_id = top_10.iloc[0]['customer_id']
    winner_total_manual = df[df['customer_id'] == winner_id]['amount'].sum()
    winner_total_func = top_10.iloc[0]['total_sales']
    
    # Allow small floating point difference (e.g. 0.00001)
    assert abs(winner_total_manual - winner_total_func) < 0.01, "Failed: Sum calculation is wrong"
    
    print("US#7 OK - Top 10 Customers feature is correct!")

if __name__ == "__main__":
    test_us_7_top_customers()
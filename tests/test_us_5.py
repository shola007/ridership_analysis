import os
import sys
import pandas as pd
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.functions import load_data, clean_data, plot_monthly_trends

# Valid data
df = clean_data(load_data())
fig = plot_monthly_trends(df)
assert fig is not None, "No figure returned"

# Check file saved
path = "output/monthly_trends.png"
assert os.path.exists(path), f"Plot not saved: {path}"

# Edge case: empty data
empty_df = pd.DataFrame()
try:
    plot_monthly_trends(empty_df)
    assert False, "Should raise error on empty data"
except ValueError:
    pass  # Expected

print("US5 OK – plot created, saved, and robust")

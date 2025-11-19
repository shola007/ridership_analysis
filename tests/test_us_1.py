from src.functions import load_data
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

df = load_data()
assert len(df) == 100000
assert df['date'].dtype == 'datetime64[ns]'
print("US#1 Test Passed")
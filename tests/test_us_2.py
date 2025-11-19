import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.functions import load_data, clean_data

df = clean_data(load_data())
assert df['amount'].dtype == float
print("US2 OK")
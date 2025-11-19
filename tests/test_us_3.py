import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.functions import load_data, clean_data, summarize_by_type

df = clean_data(load_data())
result = summarize_by_type(df)
assert len(result) == 3
print("US#3 OK")
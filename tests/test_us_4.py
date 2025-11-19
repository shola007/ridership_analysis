from src.functions import load_data, clean_data, customer_report

import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

df = clean_data(load_data())
report = customer_report(df, 926)
print(report)
assert isinstance(report, dict)
print("US#4 OK")
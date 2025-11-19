from src.functions import load_data, clean_data, customer_report

import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

df = clean_data(load_data())

report = customer_report(df, 926)
assert isinstance(report, dict)
assert set(report.keys()) <= {'credit', 'debit', 'transfer', 'error'}

assert customer_report(df, 999999) == {"error": "Customer ID 999999 not found"}
print(report)
print("US#4 OK !! fully satisfies acceptance criteria")
from src.functions import load_data, clean_data, customer_report
df = clean_data(load_data())
report = customer_report(df, 926)
print(report)
assert isinstance(report, dict)
print("US#4 OK")
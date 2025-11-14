
from src.functions import load_data

df = load_data()
assert len(df) == 100000
assert df['date'].dtype == 'datetime64[ns]'
print("US#1 Test Passed")
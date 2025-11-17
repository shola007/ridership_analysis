
from src.functions import load_data, clean_data
df = clean_data(load_data())
assert df['amount'].dtype == float
print("US2 OK")
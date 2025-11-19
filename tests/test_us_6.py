# tests/test_story6_avg_by_payment_method.py
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.functions import load_data, clean_data, get_average_sales_by_payment_type

def test_get_average_sales_by_payment_type_keys_exist():
    df = load_data(nrows=3000)
    df = clean_data(df)
    avg = get_average_sales_by_payment_type(df)
    assert isinstance(avg, dict)
    for k in ("credit", "debit", "transfer"):
        assert k in avg
print("US#6 OK")
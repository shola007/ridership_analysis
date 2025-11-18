# tests/test_story6_avg_by_payment_method.py
from analysis_functions import load_data, clean_data, get_average_sales_by_payment_type

def test_get_average_sales_by_payment_type_keys_exist():
    df = load_data(nrows=3000)
    df = clean_data(df)
    avg = get_average_sales_by_payment_type(df)
    assert isinstance(avg, dict)
    for k in ("credit", "debit", "transfer"):
        assert k in avg

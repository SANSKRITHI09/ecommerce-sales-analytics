import pandas as pd
from src.analysis import clean_orders, calculate_kpis
from src.generate_data import generate_orders

def test_generated_data_and_kpis():
    df = clean_orders(generate_orders(100, seed=5))
    k = calculate_kpis(df)
    assert len(df) == 100 and k["orders"] == 100
    assert k["revenue"] > 0 and 0 < k["profit_margin"] < 1

def test_duplicate_orders_removed():
    df = generate_orders(10, seed=3)
    cleaned = clean_orders(pd.concat([df, df.iloc[[0]]], ignore_index=True))
    assert cleaned.order_id.nunique() == 10

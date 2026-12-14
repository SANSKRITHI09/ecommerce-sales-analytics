from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "orders.csv"

def generate_orders(n=3000, seed=42):
    rng = np.random.default_rng(seed)
    dates = pd.to_datetime(rng.choice(pd.date_range("2024-01-01", "2025-12-31", freq="D"), n))
    categories = np.array(["Electronics", "Fashion", "Home", "Beauty", "Sports"])
    regions = np.array(["North", "South", "East", "West", "Central"])
    products = {"Electronics": ["Headphones", "Smart Watch", "Speaker"], "Fashion": ["T-Shirt", "Sneakers", "Backpack"], "Home": ["Lamp", "Cookware", "Bedsheet"], "Beauty": ["Skincare Kit", "Perfume", "Hair Dryer"], "Sports": ["Yoga Mat", "Dumbbells", "Running Bottle"]}
    category = rng.choice(categories, n)
    product = [rng.choice(products[c]) for c in category]
    quantity = rng.integers(1, 5, n)
    price = rng.uniform(8, 350, n).round(2)
    discount = rng.choice([0, .05, .10, .15, .20], n, p=[.45, .15, .20, .12, .08])
    revenue = quantity * price * (1 - discount)
    cost = quantity * price * rng.uniform(.48, .78, n)
    return pd.DataFrame({"order_id": [f"ORD{i:05d}" for i in range(1, n+1)], "order_date": dates, "region": rng.choice(regions, n), "category": category, "product": product, "quantity": quantity, "unit_price": price, "discount": discount, "revenue": revenue.round(2), "cost": cost.round(2), "profit": (revenue-cost).round(2), "payment_method": rng.choice(["Card", "UPI", "Net Banking", "Wallet", "Cash"], n)})

if __name__ == "__main__":
    DATA.parent.mkdir(exist_ok=True)
    df = generate_orders()
    df.to_csv(DATA, index=False)
    print(f"Generated {len(df):,} synthetic orders at {DATA}")

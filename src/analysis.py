import pandas as pd
REQUIRED = {"order_id", "order_date", "region", "category", "product", "quantity", "unit_price", "discount", "revenue", "cost", "profit", "payment_method"}

def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    missing = REQUIRED - set(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    result = df.drop_duplicates(subset=["order_id"]).copy()
    result["order_date"] = pd.to_datetime(result["order_date"], errors="coerce")
    for col in ["quantity", "unit_price", "discount", "revenue", "cost", "profit"]:
        result[col] = pd.to_numeric(result[col], errors="coerce")
    result = result.dropna(subset=["order_date", "quantity", "revenue", "profit"])
    result = result[(result.quantity > 0) & (result.revenue >= 0)]
    result["month"] = result.order_date.dt.to_period("M").astype(str)
    return result

def calculate_kpis(df: pd.DataFrame) -> dict:
    orders = df.order_id.nunique()
    revenue, profit = float(df.revenue.sum()), float(df.profit.sum())
    return {"orders": int(orders), "revenue": revenue, "profit": profit,
            "average_order_value": revenue / orders if orders else 0.0,
            "profit_margin": profit / revenue if revenue else 0.0}

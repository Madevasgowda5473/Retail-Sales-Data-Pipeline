from __future__ import annotations

import pandas as pd


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize sales transaction data."""
    cleaned = df.copy()
    cleaned = cleaned.drop_duplicates()
    cleaned = cleaned.dropna(subset=["product", "quantity", "price", "timestamp", "store_location"])

    cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    cleaned["price"] = pd.to_numeric(cleaned["price"], errors="coerce")
    cleaned["timestamp"] = pd.to_datetime(cleaned["timestamp"], errors="coerce")
    cleaned["store_location"] = cleaned["store_location"].astype(str).str.strip().str.title()
    cleaned["product"] = cleaned["product"].astype(str).str.strip().str.title()
    cleaned["category"] = cleaned["category"].astype(str).str.strip().str.title()

    cleaned = cleaned.dropna(subset=["quantity", "price", "timestamp"])
    cleaned["total_sales"] = cleaned["quantity"] * cleaned["price"]
    cleaned["date"] = cleaned["timestamp"].dt.date
    cleaned["month"] = cleaned["timestamp"].dt.to_period("M").astype(str)

    return cleaned.reset_index(drop=True)


def aggregate_daily_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate daily total revenue by store and product."""
    return (
        df.groupby(["date", "store_location", "product"], as_index=False)["total_sales"]
        .sum()
        .sort_values(["date", "total_sales"], ascending=[True, False])
    )


def build_kpi_summary(df: pd.DataFrame) -> dict:
    """Calculate core KPIs for the retail dataset."""
    total_revenue = float(df["total_sales"].sum())
    total_units = int(df["quantity"].sum())
    avg_order_value = float(df["total_sales"].mean()) if not df.empty else 0.0
    avg_price = float(df["price"].mean()) if not df.empty else 0.0

    return {
        "total_revenue": round(total_revenue, 2),
        "total_units_sold": total_units,
        "avg_order_value": round(avg_order_value, 2),
        "avg_price": round(avg_price, 2),
    }

from __future__ import annotations

import pandas as pd


def sales_trends(df: pd.DataFrame) -> pd.DataFrame:
    """Return monthly sales trend by category."""
    return (
        df.groupby(["month", "category"], as_index=False)["total_sales"]
        .sum()
        .sort_values(["month", "total_sales"], ascending=[True, False])
    )


def top_selling_products(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """Return the best-selling products by revenue."""
    return (
        df.groupby("product", as_index=False)["total_sales"]
        .sum()
        .sort_values("total_sales", ascending=False)
        .head(top_n)
    )


def store_comparison(df: pd.DataFrame) -> pd.DataFrame:
    """Compare store-level total revenue."""
    return (
        df.groupby("store_location", as_index=False)["total_sales"]
        .sum()
        .sort_values("total_sales", ascending=False)
    )

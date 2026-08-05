from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from analytics import sales_trends, store_comparison, top_selling_products
from extract import extract_sales_data
from transform import build_kpi_summary, clean_sales_data


OUTPUT_DIR = Path(__file__).resolve().parent.parent / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def plot_sales_over_time(df: pd.DataFrame) -> None:
    trend_df = sales_trends(df)
    plt.figure(figsize=(10, 5))
    for category, group in trend_df.groupby("category"):
        plt.plot(group["month"], group["total_sales"], marker="o", label=category)
    plt.title("Sales Trend by Category")
    plt.xlabel("Month")
    plt.ylabel("Total Sales")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "sales_trend.png", dpi=150)
    plt.close()


def plot_top_products(df: pd.DataFrame) -> None:
    top_df = top_selling_products(df, top_n=5)
    plt.figure(figsize=(8, 5))
    plt.bar(top_df["product"], top_df["total_sales"], color="steelblue")
    plt.title("Top Selling Products")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_products.png", dpi=150)
    plt.close()


def plot_store_comparison(df: pd.DataFrame) -> None:
    store_df = store_comparison(df)
    plt.figure(figsize=(8, 5))
    plt.bar(store_df["store_location"], store_df["total_sales"], color="darkorange")
    plt.title("Store Revenue Comparison")
    plt.xlabel("Store")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "store_comparison.png", dpi=150)
    plt.close()


def main() -> None:
    raw_df = extract_sales_data()
    cleaned_df = clean_sales_data(raw_df)
    kpis = build_kpi_summary(cleaned_df)

    print("KPIs:", kpis)
    plot_sales_over_time(cleaned_df)
    plot_top_products(cleaned_df)
    plot_store_comparison(cleaned_df)
    print(f"Dashboard charts saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()

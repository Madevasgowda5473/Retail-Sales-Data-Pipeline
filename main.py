from __future__ import annotations

import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from analytics import sales_trends, store_comparison, top_selling_products
from extract import extract_sales_data
from load import load_to_mongo
from transform import build_kpi_summary, clean_sales_data


def run_pipeline() -> None:
    raw_df = extract_sales_data()
    cleaned_df = clean_sales_data(raw_df)

    records = cleaned_df.to_dict(orient="records")
    mongo_result = load_to_mongo(records)

    kpis = build_kpi_summary(cleaned_df)
    trend_report = sales_trends(cleaned_df)
    top_products = top_selling_products(cleaned_df)
    store_report = store_comparison(cleaned_df)

    print("\nKPI Summary:")
    for key, value in kpis.items():
        print(f"- {key}: {value}")

    print("\nTop Selling Products:")
    print(top_products.head().to_string(index=False))

    print("\nStore Comparison:")
    print(store_report.to_string(index=False))

    print("\nSales Trends:")
    print(trend_report.head().to_string(index=False))

    print("\nMongoDB Load Status:")
    print(mongo_result)


if __name__ == "__main__":
    run_pipeline()

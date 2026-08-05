from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
import requests


DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SAMPLE_CSV = DATA_DIR / "sample_sales.csv"


def extract_sales_from_csv(csv_path: str | Path = SAMPLE_CSV) -> pd.DataFrame:
    """Load sales transactions from a CSV file."""
    df = pd.read_csv(csv_path)
    return df


def extract_sales_from_api(api_url: str, start_date: str, end_date: str) -> pd.DataFrame:
    """Extract transaction data from a REST API endpoint."""
    params = {"start_date": start_date, "end_date": end_date}
    response = requests.get(api_url, params=params, timeout=30)
    response.raise_for_status()

    payload = response.json()
    if "transactions" not in payload:
        raise ValueError("The API response must contain a 'transactions' key.")

    return pd.DataFrame(payload["transactions"])


def extract_sales_data(csv_path: str | Path = SAMPLE_CSV, api_url: str | None = None,
                       start_date: str | None = None, end_date: str | None = None) -> pd.DataFrame:
    """Use CSV as the default source and optionally fall back to API data."""
    if api_url and start_date and end_date:
        return extract_sales_from_api(api_url, start_date, end_date)

    return extract_sales_from_csv(csv_path)

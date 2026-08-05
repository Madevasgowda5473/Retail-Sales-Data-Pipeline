# Retail Sales Data Pipeline

A Python-based retail sales ETL project that:

- extracts sales transaction data from a CSV or REST endpoint,
- cleans and transforms the data with Pandas,
- loads the results into MongoDB collections,
- performs sales analytics and KPI calculations,
- visualizes trends using Matplotlib.

## Project Structure

- `data/sample_sales.csv` — sample sales transactions dataset for local testing
- `src/extract.py` — data extraction logic
- `src/transform.py` — cleaning and transformation functions
- `src/load.py` — MongoDB loading logic with local fallback
- `src/analytics.py` — KPI and trend calculations
- `src/dashboard.py` — chart generation for KPI visualization
- `src/main.py` — orchestrates the full ETL process

## Tech Stack

- Python
- Pandas
- MongoDB (PyMongo)
- Matplotlib
- Requests

## Quick Start

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the full pipeline:

```bash
python src/main.py
```

4. Generate the dashboard visuals:

```bash
python src/dashboard.py
```

## Example API Extraction

The extraction module is designed to work with either:

- a local CSV file, or
- a REST API response with a `transactions` array.

A sample API call structure is included in the code.

## Output

The pipeline produces:

- cleaned transaction data
- KPI summaries
- MongoDB-ready documents
- charts in the `outputs/` directory

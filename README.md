# PySpark Data Pipeline Project

## Overview
Built an end-to-end data pipeline using PySpark to ingest data from CSV and API, perform transformations, and store results.

## Architecture
CSV → API → Transform → Join → Aggregation → Output

## Features
- CSV ingestion
- API ingestion
- Data cleaning
- Join operations
- Aggregation (total orders per customer)
- Parquet + CSV fallback storage

## Tech Stack
- Python
- PySpark
- REST API

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Run pipeline:
   python main.py

## Output
- Aggregated customer order data
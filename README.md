# PySpark E-Commerce ETL Pipeline

## Project Overview

This project is a modular PySpark ETL pipeline built to process and analyze e-commerce transactional data using distributed data processing techniques.The pipeline processes synthetic e-commerce transactional data to generate analytics-ready outputs for business reporting.

The pipeline performs:

- Data ingestion
- Data validation
- Data transformation
- Business analytics generation
- Logging and monitoring
- Optimized Spark processing

The project follows a production-style ETL architecture using modular components for ingestion, validation, transformation, and loading.

---

# Project Architecture

Raw CSV Data
↓
Ingestion Layer
↓
Validation Layer
↓
Transformation Layer
↓
Analytics Generation
↓
Output CSV Files

---

# Features

- Modular ETL architecture
- PySpark-based distributed processing
- Data validation and cleansing
- Customer and product enrichment joins
- Business KPI generation
- Daily sales analytics
- City-wise revenue analytics
- Top customer analytics
- Logging and exception handling
- Config-driven pipeline paths
- Synthetic data generation for testing
- Spark optimization using repartitioning and caching

---

# Tech Stack

- Python
- PySpark
- Spark SQL
- Pandas
- Faker
- Git & GitHub

---

# Dataset Information

The project uses synthetic e-commerce datasets generated using Python and Faker library.

## Datasets

### orders.csv
Contains transactional order data.

Columns:
- order_id
- customer_id
- product_id
- quantity
- price
- order_date
- payment_type
- city

### customers.csv
Contains customer information.

Columns:
- customer_id
- customer_name
- gender
- age

### products.csv
Contains product information.

Columns:
- product_id
- product_name
- category

---

# ETL Pipeline Flow

## 1. Data Ingestion

The ingestion layer reads raw CSV files using PySpark DataFrame APIs.

## 2. Data Validation

Validation layer performs:
- Null handling
- Invalid quantity filtering
- Negative price filtering
- Duplicate removal

## 3. Data Transformation

Transformation layer performs:
- Total amount calculation
- Customer enrichment joins
- Product enrichment joins
- Aggregation generation

## 4. Analytics Generation

Generated analytics:
- Daily sales report
- City-wise revenue report
- Top customers report

## 5. Loading Layer

Processed outputs are written into CSV format for downstream analytics usage.

---

# Spark Optimization Techniques

The project includes basic Spark optimization techniques:

- Repartitioning for parallel processing optimization
- Caching for avoiding recomputation
- Modular transformations for scalable processing

---

# Logging

Pipeline execution logs are generated inside:

logs/pipeline.log

The logs track:
- Pipeline start and completion
- Dataset loading
- Validation execution
- Transformation execution
- Output generation
- Error handling

---

# Project Structure

```bash
pyspark-data-pipeline-project/
│
├── config/
├── data/
│   ├── raw/
│   
│
├── logs/
├── output/
│
├── src/
│   ├── ingestion/
│   ├── validation/
│   ├── transformation/
│   ├── loading/
│   └── utils/
│
├── tests/
│
├── generate_data.py
├── main.py
├── README.md
└── requirements.txt

```text
                +-------------------+
                |   Raw CSV Data    |
                |-------------------|
                | orders.csv        |
                | customers.csv     |
                | products.csv      |
                +-------------------+
                          |
                          v
                +-------------------+
                | Ingestion Layer   |
                |-------------------|
                | extract_csv.py    |
                +-------------------+
                          |
                          v
                +-------------------+
                | Validation Layer  |
                |-------------------|
                | Null Handling     |
                | Duplicate Removal |
                | Data Filtering    |
                +-------------------+
                          |
                          v
                +-------------------+
                | Transformation    |
                |-------------------|
                | Joins             |
                | Aggregations      |
                | KPI Generation    |
                +-------------------+
                          |
                          v
                +-------------------+
                | Analytics Outputs |
                |-------------------|
                | Daily Sales       |
                | City Revenue      |
                | Top Customers     |
                +-------------------+
                          |
                          v
                +-------------------+
                | Output Layer      |
                |-------------------|
                | CSV Output Files  |
                +-------------------+
```

# Pipeline Execution

Pipeline Started
Datasets Loaded Successfully                                                    
Validation Completed
Transformation Completed
Analytics Generated Successfully
Pipeline Completed Successfully 
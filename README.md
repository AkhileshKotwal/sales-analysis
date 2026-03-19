# Sales Transaction Analyzer

A Python script that reads a CSV file of sales transactions, cleans the data,
calculates total revenue by product category, and writes results to a new CSV.

## What it does
- Loads and validates the CSV file
- Removes duplicate transactions
- Handles missing values (fills quantity/price, drops invalid rows)
- Calculates total revenue, transaction count, and average revenue per category
- Saves results to `revenue_by_category.csv`

## Requirements
- Python 3.x
- pandas

## Installation
pip install pandas

## Usage
python sales_analysis.py

When prompted, paste the path to your CSV file.

## Input format
The CSV must have these columns:
transaction_id, date, customer_id, customer_name, product,
category, quantity, unit_price, revenue, region

## Output
A file called `revenue_by_category.csv` with columns:
- category
- transaction_count
- total_revenue
- avg_revenue
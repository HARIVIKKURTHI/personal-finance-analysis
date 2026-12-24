# Personal Finance Analysis

Cleans a year of expense records, analyses them with SQL and charts the results.
**The data is made up** by `generate_data.py`.

## Run
    pip install pandas matplotlib
    python generate_data.py
    python analysis.py

## Files
- `generate_data.py`: creates `expenses.csv`, including messy rows
- `analysis.py`: cleans the data, runs the queries, saves `dashboard.png`
- `queries.sql`: monthly spend, category share, payment methods

## Steps
1. Standardise category names.
2. Remove duplicate rows and rows with no amount.
3. Load into SQLite and query with SQL.
4. Plot monthly and category spending.

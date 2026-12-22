# Data Cleaning in Python: Ecommerce Analytics

## Project Overview
This project demonstrates how Python and Pandas can be used to identify data quality issues and prepare an ecommerce dataset for analysis.

## Objectives
- Identify missing values.
- Investigate duplicate records and order IDs.
- Detect invalid quantities.
- Apply data validation checks.
- Export the cleaned dataset.

## Tools Used
- Python
- Pandas
- Google Colab
- GitHub

## Data Quality Findings

| Issue | Finding |
|---|---|
| Missing product names | 1 |
| Completely duplicated rows | 0 |
| Duplicate order IDs | 1 |
| Invalid quantities | 1 |

## Key Learnings
- Identifying missing values using `isnull()`.
- Detecting duplicates using `duplicated()`.
- Applying validation rules.
- Creating a copy of the original dataset.
- Exporting data using `to_csv()`.

## Output
The cleaned dataset was exported as `ecommerce_orders_cleaned.csv`.

## Conclusion
This project provided practical experience in data quality assessment and data cleaning using Python and Pandas.

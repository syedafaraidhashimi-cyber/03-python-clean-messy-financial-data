# Clean Messy Financial Data | Python + Pandas

Problem: Messy financial data with duplicates, missing values, wrong formats, and invalid amounts.

What I did:
- Removed duplicate rows
- Removed rows with missing Name / Amount
- Cleaned Amount column ($ and commas removed)
- Converted Date to proper date format
- Removed negative / zero amounts
- Sorted by Date

Result:
- Before: 50 messy rows
- After: 43 clean rows in cleaned_finance.csv

Tools: Python, Pandas
Files:
- messy_finance.csv = Original dirty data
- cleaning.py = Python cleaning script
- cleaned_finance.csv = Final clean data

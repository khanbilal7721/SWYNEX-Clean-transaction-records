# Retail Sales Data Cleaning and Validation

Cleaning and validating a retail sales dataset so that it is ready for analysis in Power BI.

## Working output

| File | What it is |
|---|---|
| `data/retail-sales-raw.csv` | Input data: 525 rows, 8 columns |
| `data/retail-sales-final.csv` | Cleaned data: 500 rows, 10 columns |
| `validation/validation-template.csv` | Completed test cases T01 to T03 |
| `validation/validate.py` | Script that re-checks the cleaned data |
| `validation/validation-output.txt` | Output of the script |

## Cleaning steps

- Removed 25 exact duplicate rows.
- Changed dates from YYYY-MM-DD to DD-MM-YYYY.
- Trimmed spaces and fixed capitalisation in category values (8 rows).
- Added `Date_status` and `Final_price` columns.

## Evidence of validation

| Test | Case | Observed | Result |
|---|---|---|---|
| T01 | Normal input | Unique order IDs; formula matches in all 492 priced rows | Pass |
| T02 | Missing or empty input | 10 invalid dates and 8 missing prices are marked | Pass |
| T03 | Constraint violation | No violations left after cleaning | Pass |

Run the checks from the project folder:

```
python validation/validate.py
```

## Decisions

- **Invalid dates:** marked `N/A` and `not_valid` rather than guessed, so the orders stay in the data.
- **Missing prices:** marked `N/A`; no price was estimated.
- **Final price:** `(quantity - returned) * unit_price`, so returned units do not count.

## Limitations

- `Final_price` is 0 for the 8 orders with no price. It means unknown, not a free sale. Exclude these rows from averages.
- The total of 760,170 does not include the value of those 8 orders.
- The 10 orders without a valid date cannot be used in month-wise analysis.
- `N/A` is text, so set the data types in Power BI and handle the resulting errors as blanks.
- The Power BI dashboard is not part of this version.

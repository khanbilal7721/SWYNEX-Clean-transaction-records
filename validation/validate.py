"""Checks the cleaned retail sales data. Standard library only.
Run from the project folder: python validation/validate.py"""
import csv

def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

raw = load("data/retail-sales-raw.csv")
rows = load("data/retail-sales-final.csv")
priced = [r for r in rows if r["unit_price"] != "N/A"]
unpriced = [r for r in rows if r["unit_price"] == "N/A"]
unique_raw = {tuple(r.values()) for r in raw}

checks = {
    "T01 order_id is unique": len({r["order_id"] for r in rows}) == len(rows),
    "T01 Final_price matches formula": all(
        float(r["Final_price"]) == (int(r["quantity"]) - int(r["returned"])) * float(r["unit_price"])
        for r in priced),
    "T02 invalid dates are marked": all(
        (r["date"] in ("N/A", "")) == (r["Date_status"] == "not_valid") for r in rows),
    "T02 missing price has Final_price 0": all(float(r["Final_price"]) == 0 for r in unpriced),
    "T03 duplicates removed": len(rows) == len(unique_raw),
    "T03 four categories only": {r["Category"] for r in rows} == {"Accessories", "Electronics", "Home", "Office"},
    "T03 quantity above 0": all(int(r["quantity"]) > 0 for r in rows),
    "T03 returned is 0 or 1": all(r["returned"] in ("0", "1") for r in rows),
    "T03 cost not above price": all(float(r["unit_cost"]) <= float(r["unit_price"]) for r in priced),
}

print(f"Raw rows: {len(raw)} | Final rows: {len(rows)} | Missing price: {len(unpriced)}")
print(f"Total Final_price: {sum(float(r['Final_price']) for r in rows):,.0f}")
for name, ok in checks.items():
    print(f"{'PASS' if ok else 'FAIL'}  {name}")

"""Reproduce the launch example offline. Run from any directory with Python 3.10+."""
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


records = rows("endpoints.csv")
for record in records:
    if record["measure"] != "5-year relative survival":
        raise ValueError("Different endpoint: review its definition before comparing")
    print(f"{record['stage']} | {record['measure']} | {float(record['percent']):.1f}%")
print("Stage groups:", len({r["stage"] for r in records}))
print("Registry series:", len({r["registry"] for r in records}))
print("Permanent cure established by this table: no")

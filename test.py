"""Integration checks on the fixed seed, after python run.py."""

import runpy
import sqlite3
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook

out = Path("build")
orders = pd.read_csv(out / "orders.csv")
etl = runpy.run_path("06-pipeline/main.py")
db = sqlite3.connect(":memory:")
for _ in range(2):
    etl["load"](orders, db)
    assert db.execute("SELECT count(*) FROM orders").fetchone()[0] == 20561
bad = orders.copy()
bad.loc[0, "units"] = 0
try:
    etl["load"](bad, db)
except sqlite3.IntegrityError:
    assert db.execute("SELECT count(*) FROM orders").fetchone()[0] == len(orders)
else:
    raise AssertionError("Bad snapshot accepted")
assert (
    orders.id.is_unique
    and orders.profit.sum() == pd.read_csv(out / "segments.csv").profit.sum()
)
assert load_workbook(out / "sales.xlsx")["H2 comparison"]["B3"].value == 11626475
assert pd.read_csv(out / "backtest.csv").shape == (6, 4)
assert pd.read_csv(out / "reorder.csv").order_units.tolist() == [4, 46, 24]
risk = pd.read_csv(out / "risk.csv")
assert len(risk) == 1240 and risk.risk.between(0, 1).all()
snap = runpy.run_path("04-churn/main.py")["snapshot"]
orders.day = pd.to_datetime(orders.day)
past = snap(orders[orders.day < "2025-11-01"], "2025-11-01")
full = snap(orders, "2025-11-01")
assert past.drop(columns="churn").equals(full.drop(columns="churn"))
ask = runpy.run_path("07-assistant/main.py")["answer"]
for key in ["orders", "revenue", "profit", "units", "customers", "margin"]:
    assert key in ask(key)[2][0]
assert ask("profit by product in 2025")[2][0]["profit"] == 2178870
assert ask("sales")[2][0]["revenue"] == orders.revenue.sum()
for q in ["weather", "sales by invalid", "revenue in 2030", "sales for lamps"]:
    try:
        ask(q)
    except ValueError:
        continue
    raise AssertionError(q)
print("All portfolio checks passed")

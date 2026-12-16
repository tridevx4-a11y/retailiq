"""One row per completed, single-product order. INR, whole rupees."""

from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

OUT = Path("build")
CATALOG = pd.DataFrame(
    [("Mug", 500, 280), ("Lamp", 1500, 970), ("Bag", 1000, 560)],
    columns=["product", "price", "cost"],
)


def generate():
    rng = np.random.default_rng(42)
    customers = np.arange(1, 1501)
    rates = rng.gamma(1.4, 0.008, len(customers))
    regions = rng.choice(["North", "South", "West", "East"], len(customers))
    rows = []
    for i, day in enumerate(pd.date_range("2024-01-01", "2025-12-31")):
        weekend = 1.65 if day.weekday() >= 5 else 1
        promo = day >= pd.Timestamp("2025-07-01")
        active = rng.random(len(rates)) < rates * weekend * (1 + i / 1600) * (
            1.48 if promo else 1
        )
        for j in np.flatnonzero(active):
            rows.append(
                (
                    len(rows) + 1,
                    str(day.date()),
                    customers[j],
                    regions[j],
                    rng.choice(["Mug", "Lamp", "Bag"]),
                    rng.integers(1, 4),
                    rng.choice([20, 25, 30] if promo else [0, 5, 10]),
                )
            )
    raw = pd.DataFrame(
        rows, columns="id day customer region product units discount".split()
    )
    raw.loc[::199, "region"] = None
    return pd.concat([raw, raw.head(23)], ignore_index=True)


def clean(raw):
    orders = raw.drop_duplicates().copy()
    if orders.id.duplicated().any():
        raise ValueError("Conflicting records for an order ID")
    if not orders.discount.between(0, 100).all() or not orders.units.gt(0).all():
        raise ValueError("Invalid price adjustment or quantity")
    orders["region"] = orders.region.fillna("Unknown")
    orders = orders.merge(CATALOG, how="left", validate="many_to_one")
    if orders.isna().any().any():
        raise ValueError("Incomplete order or unknown product")
    orders["revenue"] = orders.units * orders.price * (100 - orders.discount) // 100
    orders["profit"] = orders.revenue - orders.units * orders.cost
    return orders


def load(orders, db):
    # Keep the previous snapshot intact until all rows pass constraints.
    with db:
        db.execute("BEGIN")
        db.execute("DROP TABLE IF EXISTS orders")
        db.execute("""CREATE TABLE orders(
          id INTEGER PRIMARY KEY, day TEXT, customer INTEGER, region TEXT,
          product TEXT, units INTEGER CHECK(units > 0), discount INTEGER,
          price INTEGER, cost INTEGER, revenue INTEGER, profit INTEGER)""")
        db.executemany(
            "INSERT INTO orders VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            orders.itertuples(index=False, name=None),
        )
        db.execute("CREATE INDEX daily ON orders(day, product)")


if __name__ == "__main__":
    raw = generate()
    raw.to_csv(OUT / "raw.csv", index=False)
    orders = clean(pd.read_csv(OUT / "raw.csv"))
    db = sqlite3.connect(OUT / "shop.db")
    load(orders, db)
    db.close()
    orders.to_csv(OUT / "orders.csv", index=False)
    print(
        len(raw),
        "raw →",
        len(orders),
        "orders,",
        (orders.region == "Unknown").sum(),
        "unknown regions",
    )

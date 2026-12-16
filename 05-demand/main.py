"""Weekly procurement. Every forecast uses only data available before Monday."""

import pandas as pd

orders = pd.read_csv("build/orders.csv", parse_dates=["day"])
daily = orders.pivot_table(
    index="day", columns="product", values="units", aggfunc="sum"
)
daily = daily.reindex(pd.date_range("2024-01-01", "2025-12-31")).fillna(0)
weekly = (
    daily.resample("W-MON", label="left", closed="left").sum().iloc[:-1]
)  # incomplete week
pred = weekly.shift(1).rolling(4).mean()
baseline = weekly.shift(1)
evaluation = []
for product in weekly:
    actual = weekly[product].tail(12)
    for method, forecasts in [("last week", baseline), ("four weeks", pred)]:
        error = actual - forecasts[product].tail(12)
        evaluation.append(
            [product, method, error.abs().mean(), error.abs().sum() / actual.sum()]
        )
scores = pd.DataFrame(evaluation, columns=["product", "method", "MAE", "WAPE"])
print(scores.round(3))
scores.to_csv("build/backtest.csv", index=False)
# Reconstruct the forecast that could have been issued on Dec 29.
plan = weekly.tail(4).mean().round().astype(int).rename("forecast")
stock = pd.Series({"Mug": 180, "Lamp": 160, "Bag": 205}, name="on_hand")
plan = pd.concat([plan, stock], axis=1)
plan["order_units"] = (plan.forecast - plan.on_hand).clip(lower=0)
print(plan)
plan.to_csv("build/reorder.csv")

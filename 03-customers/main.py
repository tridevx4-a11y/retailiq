import pandas as pd
import numpy as np

df = pd.read_csv("build/orders.csv", parse_dates=["day"])
rfm = df.groupby("customer").agg(
    last=("day", "max"),
    frequency=("id", "size"),
    spend=("revenue", "sum"),
    profit=("profit", "sum"),
)
rfm["recency"] = (pd.Timestamp("2026-01-01") - rfm["last"]).dt.days
threshold = rfm.spend.quantile(0.75)
rfm["segment"] = np.select(
    [
        (rfm.recency > 90) & (rfm.spend >= threshold),
        rfm.recency > 90,
        rfm.spend >= threshold,
        rfm.frequency == 1,
    ],
    ["Lapsed high spend", "Lapsed", "Active high spend", "First order"],
    default="Returning",
)
summary = rfm.groupby("segment").agg(
    customers=("spend", "size"),
    revenue=("spend", "sum"),
    median_orders=("frequency", "median"),
    profit=("profit", "sum"),
)
summary["share_pct"] = (100 * summary.revenue / summary.revenue.sum()).round(2)
print("Spend cutoff", threshold)
print(summary.to_string())
rfm.to_csv("build/rfm.csv")
summary.to_csv("build/segments.csv")

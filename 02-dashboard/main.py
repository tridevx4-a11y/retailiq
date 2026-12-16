from pathlib import Path
import pandas as pd

sales = pd.read_csv("build/orders.csv")
sales["month"] = sales.day.str[:7]
groups = sales.groupby(["month", "product", "region"])
summary = groups.agg(
    orders=("id", "size"), revenue=("revenue", "sum"), profit=("profit", "sum")
).reset_index()
template = Path("02-dashboard/template.html").read_text()
Path("build/dashboard.html").write_text(
    template.replace("DATA_HERE", summary.to_json(orient="values"))
)
print("Dashboard slices", len(summary))

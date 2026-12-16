from pathlib import Path
import sqlite3
import pandas as pd
from openpyxl.styles import Font, PatternFill

db = sqlite3.connect("build/shop.db")
table = pd.read_sql(Path("01-sales/margins.sql").read_text(), db)
db.close()
table.to_csv("build/margins.csv", index=False)
totals = table.groupby("year")[["revenue", "profit", "discounts", "units"]].sum()
totals["margin_pct"] = 100 * totals.profit / totals.revenue
print(table.to_string(index=False))
print(totals.round(2), totals.pct_change().iloc[-1])
with pd.ExcelWriter("build/sales.xlsx", engine="openpyxl") as writer:
    table.to_excel(writer, sheet_name="Products", index=False)
    totals.to_excel(writer, sheet_name="H2 comparison")
    for sheet in writer.sheets.values():
        sheet.freeze_panes = "B2"
        sheet.auto_filter.ref = sheet.dimensions
        for cell in sheet[1]:
            cell.font = Font(color="FFFFFF", bold=True)
            cell.fill = PatternFill("solid", fgColor="112840")
            sheet.column_dimensions[cell.column_letter].width = 18
        for row in sheet.iter_rows(min_row=2):
            for cell in row:
                if cell.data_type == "n":
                    cell.number_format = "#,##0.00" if cell == row[-1] else "#,##0"

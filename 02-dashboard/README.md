# Business intelligence dashboard

**Which products and regions have the weakest margin?**

Select Lamp in 2025 with all regions. Gross margin is 13.8% compared with 31.9% in 2024. The bars rescale with each filter, so compare totals between views. Unknown is a missing region. An empty month has no margin.

## How it works

Download [dashboard.html](dashboard.html) and open it in a browser. It contains all 346 aggregated slices for both years, with no external dependencies. Each selection shows July through December. Hover over a bar for the exact amount. Rebuild from the template with the Python stage.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 02-dashboard/main.py
```

## Try it yourself

Import build/orders.csv into Power BI with the table name orders. Add [these DAX measures](measures.dax) separately, set day to Date and filter months to July through December. Reproduce the four cards and check the totals against the HTML. The HTML dashboard runs independently. No PBIX is included.

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project

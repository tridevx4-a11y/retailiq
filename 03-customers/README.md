# Customer segmentation

**How concentrated is customer spending?**

The 357 active high spenders contribute 54.29% of revenue. Only two lapsed customers meet the high spend threshold. Review [segment totals](../results/segments.csv) before investing in a separate campaign for such a small group. Earlier customers have had longer to accumulate spend.

## How it works

Group orders by customer as of 1 January 2026. Recency measures days since the latest order. Frequency counts orders. Monetary value is cumulative revenue. A gap above 90 days takes priority over active status. High spend begins at the 75th percentile, ₹33,906.25.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 03-customers/main.py
```

## Try it yourself

Change the 90-day rule to 60 days in both conditions. Compare the change in lapsed customers and revenue share.

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project

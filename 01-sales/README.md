# Sales and profitability

**Why did gross profit fall as sales grew?**

Lamp profit fell by ₹591,580, accounting for 79.3% of the ₹746,115 decline. Check the [product table](../results/margins.csv). Discounts rose sharply in the simulation. Test a smaller lamp discount with a randomized holdout before changing prices. The simulation changes volume and discounts together, so it cannot identify price elasticity.

## How it works

Read [the SQL](margins.sql) first. It compares July through December in both years, groups orders by product and divides total gross profit by total revenue. Run the Python stage to export build/sales.xlsx with product filters and an H2 summary.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 01-sales/main.py
```

## Try it yourself

Open the workbook and divide total profit by total revenue. Why does averaging the three product margins give another answer?

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project

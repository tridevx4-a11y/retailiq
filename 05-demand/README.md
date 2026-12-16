# Demand and replenishment

**How many units should purchasing order next week?**

The four-week average had lower error for all three products in the [backtest](../results/backtest.csv). For the week starting 29 December 2025, the [example plan](../results/reorder.csv) calls for 4 bags, 46 lamps and 24 mugs. Stock is fictional. The plan assumes immediate delivery and no safety stock or lost sales.

## How it works

Fill days without sales with zeros. Sum Monday through Sunday and exclude the final incomplete week. For each of 12 test weeks compare the previous week with the previous four weeks’ average. MAE is mean absolute error in units. WAPE divides total absolute error by total actual demand.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 05-demand/main.py
```

## Try it yourself

Add a one-week safety buffer. How much extra stock would that tie up at catalog cost?

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project

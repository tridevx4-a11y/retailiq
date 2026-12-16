# Customer churn prediction

**Who is unlikely to buy again in the next 60 days?**

Among 1,240 test customers, 25.5% did not return. ROC AUC was 0.751 and average precision was 0.453. At a 0.50 threshold precision was 51.4% and recall only 17.4%. Many inactive buyers would be missed. Run a controlled retention experiment before treating these scores as evidence of campaign impact.

## How it works

For customers active in the previous 120 days, calculate recency, order count and spend. Fit scaled logistic regression on four historical snapshots. Test at 1 November 2025 using subsequent purchases only as labels. Customers can recur across periods. This measures future risk among known buyers.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 04-churn/main.py
```

## Try it yourself

Use a separate historical validation window to choose a threshold for a 100-person contact budget. Keep November for the final evaluation.

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project

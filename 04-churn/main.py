"""Predict no orders in the next 60 days for recently active customers."""

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    precision_score,
    recall_score,
)

FEATURES = ["recency", "frequency", "spend"]


def snapshot(orders, date):
    cut = pd.Timestamp(date)
    previous = orders[
        orders.day.between(cut - pd.Timedelta(days=120), cut, inclusive="left")
    ]
    future = orders[
        orders.day.between(cut, cut + pd.Timedelta(days=60), inclusive="left")
    ]
    x = previous.groupby("customer").agg(
        last=("day", "max"), frequency=("id", "size"), spend=("revenue", "sum")
    )
    x["recency"] = (cut - x.pop("last")).dt.days
    x["churn"] = (~x.index.isin(future.customer)).astype(int)
    return x


if __name__ == "__main__":
    data = pd.read_csv("build/orders.csv", parse_dates=["day"])
    train = pd.concat(
        [
            snapshot(data, d)
            for d in ["2024-06-01", "2024-10-01", "2025-03-01", "2025-07-01"]
        ]
    )
    test = snapshot(data, "2025-11-01")
    model = make_pipeline(StandardScaler(), LogisticRegression())
    model.fit(train[FEATURES], train.churn)
    test["risk"] = model.predict_proba(test[FEATURES])[:, 1]
    y = test.churn
    print(
        "Test customers",
        len(y),
        "prevalence",
        y.mean(),
        "ROC AUC",
        roc_auc_score(y, test.risk),
        "average precision",
        average_precision_score(y, test.risk),
        "precision at .5",
        precision_score(y, test.risk >= 0.5, zero_division=0),
        "recall",
        recall_score(y, test.risk >= 0.5, zero_division=0),
    )
    test.sort_values("risk", ascending=False).to_csv("build/risk.csv")

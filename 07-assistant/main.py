"""Retrieve a reviewed metric and compile a constrained SQL query."""

import json
import os
import re
import sqlite3
import sys
from urllib.request import Request, urlopen
from sklearn.feature_extraction.text import TfidfVectorizer

METRICS = {
    "revenue": ("SUM(revenue)", ["sales", "revenue", "turnover", "money earned"]),
    "profit": ("SUM(profit)", ["profit", "gross profits", "earnings"]),
    "margin": (
        "ROUND(100.0*SUM(profit)/NULLIF(SUM(revenue),0),2)",
        ["margin", "profit margin", "profitability"],
    ),
    "orders": ("COUNT(*)", ["orders", "order count", "purchases", "transactions"]),
    "units": ("SUM(units)", ["units", "quantity", "items sold"]),
    "customers": (
        "COUNT(DISTINCT customer)",
        ["customers", "unique shoppers", "buyers"],
    ),
}
GROUPS = {
    "product": "product",
    "region": "region",
    "month": "substr(day,1,7)",
    "year": "substr(day,1,4)",
}
EXAMPLES = [
    (phrase, key) for key, (_, phrases) in METRICS.items() for phrase in phrases
]
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
matrix = vectorizer.fit_transform([text for text, key in EXAMPLES])


def metric_for(question):
    model = os.getenv("RETAILIQ_MODEL")
    if model:
        prompt = (
            "Reply with only one metric key or unknown. Keys are "
            + ", ".join(METRICS)
            + ". Question is "
            + question
        )
        payload = json.dumps(dict(model=model, prompt=prompt, stream=False)).encode()
        request = Request(
            "http://127.0.0.1:11434/api/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        with urlopen(request, timeout=45) as response:
            key = json.load(response)["response"].strip().lower()
        if key not in METRICS:
            raise ValueError("Unrecognized metric")
        return key
    scores = (matrix @ vectorizer.transform([question]).T).toarray().ravel()
    if scores.max() < 0.25:
        raise ValueError("Ask for sales, profit, margin, orders, units or customers.")
    return EXAMPLES[scores.argmax()][1]


def answer(question):
    question = question.lower().strip().rstrip("?")
    match = re.fullmatch(
        r"([a-z ]+?)(?: by (region|product|month|year))?(?: in (2024|2025))?", question
    )
    if not match or re.search(
        r"\b(by|in|and|for|excluding|except|without|north|south|west|east|lamps?|bags?|mugs?|last|first|top|average)\b",
        match[1],
    ):
        raise ValueError(
            "Try one metric, optionally by product, region, month or year, then in 2025 or in 2024."
        )
    metric = metric_for(match[1])
    dimension = GROUPS.get(match[2])
    sql = "SELECT " + (dimension + " AS bucket, " if dimension else "")
    sql += METRICS[metric][0] + " AS " + metric + " FROM orders"
    params = []
    if match[3]:
        sql += " WHERE substr(day,1,4) = ?"
        params.append(match[3])
    if dimension:
        sql += " GROUP BY 1 ORDER BY 1"
    db = sqlite3.connect("file:build/shop.db?mode=ro", uri=True)
    try:
        cursor = db.execute(sql, params)
        return (
            sql,
            params,
            [dict(zip([c[0] for c in cursor.description], row)) for row in cursor],
        )
    finally:
        db.close()


if __name__ == "__main__":
    print(answer(" ".join(sys.argv[1:]) or "profit by product in 2025"))

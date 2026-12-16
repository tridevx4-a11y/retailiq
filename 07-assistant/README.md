# Ask RetailIQ

**Can a manager retrieve figures without writing SQL?**

Try “profit by product in 2025”. Bag gross profit is ₹2,178,870 for the full year. Try “sales by month in 2024”. Scope is one measure, optional grouping by product, region, year or month, and optional year. Extra qualifiers may be misinterpreted. This is a constrained prototype.

## How it works

With extras.txt installed run streamlit run 07-assistant/app.py from the root. The default engine uses TF-IDF phrase matching. It selects from six metric expressions and four grouping dimensions, binds year values and queries SQLite in read-only mode. Read the SQL before relying on a result.

## Run from the repository root

Follow the [setup steps](../README.md#run-locally) once. Then repeat just this stage.

```sh
python 07-assistant/main.py
```

## Try it yourself

Compare “sales” with “margin”. For optional local LLM routing set RETAILIQ_MODEL to an installed Ollama model and start the local service on port 11434. Only the metric phrase goes to the model. SQL remains template-based. The optional model path requires a separate model installation and was not validated with live weights.

[All seven projects](../README.md) · Synthetic data · AI-assisted learning project

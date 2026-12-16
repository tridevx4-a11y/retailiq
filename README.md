# RetailIQ

**Sales rose 40%. Why did gross profit fall 25%?** Seven connected projects explore this question and the decisions a retailer faces next. The starting point is a fictional Indian shop selling bags, lamps and mugs.

![H2 revenue rose from 8.31 to 11.63 million rupees while gross profit declined from 3.02 to 2.27 million](results/review.svg)

Lamps account for **79% of the gross profit decline** between the second halves of 2024 and 2025. Their margin fell from 31.91% to 13.76%. The next experiment would compare smaller lamp discounts against the current offer, measuring gross profit per visitor.

[Open the dashboard file](02-dashboard/dashboard.html) · [See the underlying numbers](results/margins.csv) · [Read the SQL](01-sales/margins.sql)

Download the HTML file and open it locally to use the filters. No account or installation is required for the dashboard.

## Seven projects

| Project | Decision or question | Methods |
| --- | --- | --- |
| [01 · Sales analysis](01-sales) | Which product explains most of the decline? | SQL, pandas, Excel |
| [02 · BI dashboard](02-dashboard) | Compare regions and products across years | HTML, JavaScript, DAX measures |
| [03 · Customer behavior](03-customers) | Who contributes most of the revenue? | Recency, frequency and spending |
| [04 · Churn prediction](04-churn) | Who may stop ordering for 60 days? | Logistic regression, time-based evaluation |
| [05 · Inventory forecast](05-demand) | What should the shop reorder? | Rolling backtest, baseline, MAE and WAPE |
| [06 · Data pipeline](06-pipeline) | Can the same feed safely run twice? | HTTP, validation, SQLite, PostgreSQL |
| [07 · AI assistant](07-assistant) | Can a manager query the data in plain English? | Streamlit, TF-IDF, optional local LLM |

## Run locally

Use Python 3.12. From a macOS or Linux terminal run

```sh
git clone https://github.com/tridevx4-a11y/retailiq.git
cd retailiq
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py
python test.py
```

The pipeline runs first. Look in **build/** for raw and clean CSVs, the SQLite database, an Excel workbook, the dashboard, customer segments, churn scores, forecast errors and a reorder plan. Repeating the run refreshes these generated files.

```sh
python 07-assistant/main.py "profit by product in 2025"
# Optional dashboard test with Node.js
node 02-dashboard/test.cjs
# Optional app and PostgreSQL dependencies
python -m pip install -r extras.txt
streamlit run 07-assistant/app.py
```

## Data and assumptions

This is an **AI-assisted learning portfolio**. ChatGPT generated the code, exercises and synthetic case study. All results describe simulated purchases. No employer or customer data is included.

- Each row represents one completed order for one product. IDs identify orders and customers. Dates cover January 2024 through December 2025. Regions include an Unknown bucket.
- The seeded generator varies buying frequency by customer, weekend and time. From July 2025 it increases order probability and discounts together. These are scenario assumptions. Observed sales changes cannot establish causation.
- Revenue is quantity times list price after the percentage discount. Gross profit deducts product cost only. Margins use the ratio of totals. The dashboard compares July–December each year. The assistant uses full calendar years unless otherwise described.
- To practice, start with the sales workbook. Recompute lamp profit for H2 2025, check it against the SQL, then explain why an increase in units sold can coexist with a drop in profit.

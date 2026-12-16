WITH periods AS (
  SELECT product, substr(day,1,4) AS year, units, revenue, profit,
         price * units - revenue AS markdown
  FROM orders WHERE substr(day,6,2) >= '07'
)
SELECT year, product, SUM(units) AS units, SUM(revenue) AS revenue,
       SUM(markdown) AS discounts, SUM(profit) AS profit,
       ROUND(100.0 * SUM(profit) / NULLIF(SUM(revenue),0), 2) AS margin_pct
FROM periods GROUP BY year, product ORDER BY year, product

# Retail Sales Analysis 📊

**Problem:** Which categories, products and cities drive retail revenue, and how do customers pay, return products and buy again? This project answers those questions for a retail store using **Python (Pandas, Matplotlib)** and **SQL (SQLite)**.

![Revenue by category](revenue_by_category.png)

## Key findings
- Total revenue **₹66.5 lakh** from **2,825 completed orders** (returned orders excluded); average order value **₹2,353**
- **Electronics** is the top category (**36.5%** of revenue) — it drives over a third of revenue, so stock-outs there would hurt most
- **Chennai** is the top city by revenue, followed by Bengaluru; **Smart Watch** is the top product
- **UPI** is the biggest payment method by revenue
- Return rate **5.8%** (returned orders ÷ all 3,000 orders); **50.1%** of customers ordered more than once

## How to run
```bash
pip install pandas numpy matplotlib
python3 analysis.py
```
This regenerates the data, SQL results, charts and `REPORT.md`.

## Data source
Realistic **sample/synthetic retail data** generated for this portfolio project (3,000 orders, Jan–Dec 2025) — not real company data. The cleaning, SQL and analysis methods are the same as used on real sales data.

## What I did
- Cleaned data: removed duplicate orders, handled missing values, calculated revenue after discount, excluded returns from revenue KPIs
- Wrote SQL queries with `GROUP BY`, aggregate functions, `ORDER BY` and `LIMIT`
- Analysed KPIs, monthly trend, category/city/product revenue, payment methods, returns and repeat customers in Pandas
- Visualised results with Matplotlib (values shown in ₹ lakh)

## Files
- `analysis.py` — full reproducible analysis
- `queries.sql` — SQL queries used
- `retail_sales_clean.csv` — cleaned dataset
- `REPORT.md` — full findings and recommendations
- Chart PNG files — monthly trend, category, city, top products, payment methods

## Skills shown
Python · SQL · Pandas · Data Cleaning · EDA · Data Visualisation · Business Insights

## Connect
Sneka G — LinkedIn: https://www.linkedin.com/in/sneka-g-514aa8235

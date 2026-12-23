# Retail Sales Analysis — Project Report
**By Sneka G** | Python (Pandas, Matplotlib) + SQL (SQLite)

> Dataset: realistic sample/synthetic retail data generated for this portfolio project
> (3,000 orders, Jan–Dec 2025). Methods are the same as used on real sales data.

## Business questions
1. How much revenue did the store make, and how is it trending month by month?
2. Which categories, products and cities drive revenue?
3. How do customers pay, and how often do they return products or buy again?

## Data cleaning
- Raw rows: 3015; after removing duplicate orders: 3000
- Missing city values filled as "Unknown"
- Revenue calculated as quantity × unit price × (1 − discount)
- Returned orders (5.8% of orders) excluded from revenue KPIs

## Key findings
- **Total revenue:** ₹6,647,775 from 2,825 completed orders
- **Average order value:** ₹2,353
- **Best month:** 2025-02 (₹656,777)
- **Top category:** Electronics (₹2,425,757, 36.5% of revenue)
- **Top city:** Chennai (₹1,722,437)
- **Top product:** Smart Watch (₹627,211)
- **Most used payment method by revenue:** UPI
- **Repeat customers:** 50.1% of customers ordered more than once
- **Return rate:** 5.8%

## Recommendations
- Electronics drives over a third of revenue, so stock-outs there would hurt most — protect stock and promotions for Electronics first.
- Plan campaigns before the peak month (2025-02) and investigate low months.
- Focus marketing on Chennai and Bengaluru, while testing offers in smaller cities.
- Keep UPI checkout smooth, since digital payments dominate revenue.
- Reduce returns with better product descriptions and quality checks.

## Files
- `analysis.py` — full reproducible analysis
- `queries.sql` — SQL queries used
- `retail_sales_clean.csv` — cleaned dataset
- Chart PNG files in this repository

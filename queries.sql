-- Retail Sales Analysis: SQL queries (SQLite)

-- revenue_by_category
SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY category ORDER BY revenue DESC;

-- revenue_by_city
SELECT city, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY city ORDER BY revenue DESC;

-- monthly_revenue
SELECT month, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY month ORDER BY month;

-- top_products
SELECT product, category, SUM(quantity) AS units_sold, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY product, category ORDER BY revenue DESC LIMIT 10;

-- payment_methods
SELECT payment_method, COUNT(*) AS orders, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY payment_method ORDER BY revenue DESC;

-- discount_impact
SELECT discount_pct, COUNT(*) AS orders, ROUND(AVG(revenue),2) AS avg_order_value FROM sales GROUP BY discount_pct ORDER BY discount_pct;


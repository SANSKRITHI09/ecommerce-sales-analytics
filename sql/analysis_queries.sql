-- Revenue and profit by category
SELECT category, ROUND(SUM(revenue), 2) AS total_revenue, ROUND(SUM(profit), 2) AS total_profit
FROM orders GROUP BY category ORDER BY total_revenue DESC;

-- Monthly revenue trend (SQLite)
SELECT strftime('%Y-%m', order_date) AS month, ROUND(SUM(revenue), 2) AS revenue
FROM orders GROUP BY month ORDER BY month;

-- Best performing regions
SELECT region, COUNT(DISTINCT order_id) AS orders, ROUND(SUM(revenue), 2) AS revenue
FROM orders GROUP BY region ORDER BY revenue DESC;

-- Average order value
SELECT ROUND(SUM(revenue) / COUNT(DISTINCT order_id), 2) AS average_order_value FROM orders;

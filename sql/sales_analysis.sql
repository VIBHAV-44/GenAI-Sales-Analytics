-- SQLite-compatible queries. Import data/sales_data.csv as a table named sales.
-- 1. Overall KPIs
SELECT COUNT(DISTINCT order_id) AS total_orders, SUM(quantity) AS units_sold,
       ROUND(SUM(revenue),2) AS total_revenue, ROUND(SUM(profit),2) AS total_profit,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(revenue),0),2) AS profit_margin_pct,
       ROUND(SUM(revenue)/NULLIF(COUNT(DISTINCT order_id),0),2) AS average_order_value
FROM sales;

-- 2. Monthly sales
SELECT strftime('%Y-%m',order_date) AS month, SUM(revenue) AS revenue,
       SUM(profit) AS profit, COUNT(DISTINCT order_id) AS orders
FROM sales GROUP BY month ORDER BY month;

-- 3. Category and region performance
SELECT category, SUM(revenue) AS revenue, SUM(profit) AS profit
FROM sales GROUP BY category ORDER BY revenue DESC;
SELECT region, SUM(revenue) AS revenue, SUM(profit) AS profit
FROM sales GROUP BY region ORDER BY revenue DESC;

-- 4. Top products
SELECT product_name, SUM(revenue) AS revenue, SUM(profit) AS profit,
       SUM(quantity) AS units_sold
FROM sales GROUP BY product_name ORDER BY revenue DESC LIMIT 10;

-- 5. Sales channel mix
SELECT sales_channel, SUM(revenue) AS revenue,
       ROUND(100.0*SUM(revenue)/(SELECT SUM(revenue) FROM sales),2) AS revenue_share_pct
FROM sales GROUP BY sales_channel ORDER BY revenue DESC;

-- 6. Repeat customers
SELECT customer_id, COUNT(DISTINCT order_id) AS order_count, SUM(revenue) AS customer_revenue
FROM sales GROUP BY customer_id HAVING COUNT(DISTINCT order_id)>1 ORDER BY customer_revenue DESC;

-- 7. Discount analysis
SELECT discount_pct, SUM(revenue) AS revenue, SUM(profit) AS profit, COUNT(*) AS order_lines
FROM sales GROUP BY discount_pct ORDER BY discount_pct;

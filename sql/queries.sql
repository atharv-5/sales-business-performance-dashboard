-- =========================================================
-- SALES & BUSINESS PERFORMANCE DASHBOARD - SQL QUERIES
-- Database: sales_db
-- Table: sales_data
-- =========================================================

-- 1. OVERALL BUSINESS HIGH-LEVEL KPIS
SELECT 
    ROUND(SUM(sales)::numeric, 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    ROUND(AVG(shipping_days)::numeric, 1) AS avg_shipping_days
FROM sales_data;

-- 2. MONTHLY REVENUE TRENDS
SELECT 
    DATE_TRUNC('month', order_date::date)::DATE AS sales_month,
    ROUND(SUM(sales)::numeric, 2) AS monthly_revenue,
    COUNT(DISTINCT order_id) AS monthly_orders
FROM sales_data
GROUP BY sales_month
ORDER BY sales_month ASC;

-- 3. TOP 5 CATEGORIES & SUB-CATEGORIES BY REVENUE
SELECT 
    category,
    sub_category,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    COUNT(DISTINCT order_id) AS total_orders
FROM sales_data
GROUP BY category, sub_category
ORDER BY total_sales DESC
LIMIT 5;

-- 4. REGIONAL SALES & CUSTOMER BREAKDOWN
SELECT 
    region,
    COUNT(DISTINCT customer_id) AS unique_customers,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales)::numeric, 2) AS regional_revenue
FROM sales_data
GROUP BY region
ORDER BY regional_revenue DESC;

-- 5. TOP 10 HIGH-VALUE CUSTOMERS
SELECT 
    customer_id,
    customer_name,
    segment,
    COUNT(DISTINCT order_id) AS total_orders_placed,
    ROUND(SUM(sales)::numeric, 2) AS total_spent
FROM sales_data
GROUP BY customer_id, customer_name, segment
ORDER BY total_spent DESC
LIMIT 10;

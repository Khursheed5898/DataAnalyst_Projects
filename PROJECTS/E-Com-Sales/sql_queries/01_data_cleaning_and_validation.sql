-- =====================================================================
-- 01: DATA CLEANING, SANITIZATION & INTEGRITY VALIDATION
-- E-Commerce Sales & Customer Churn Analysis
-- =====================================================================

-- Step 1: Check for duplicate order IDs
WITH duplicate_check AS (
    SELECT 
        order_id,
        COUNT(*) AS occurrence_count
    FROM orders
    GROUP BY order_id
    HAVING COUNT(*) > 1
)
SELECT * FROM duplicate_check;

-- Step 2: Identify and handle missing or invalid dates
SELECT 
    COUNT(*) AS total_orders,
    SUM(CASE WHEN order_date IS NULL THEN 1 ELSE 0 END) AS null_order_dates,
    SUM(CASE WHEN order_status != 'Cancelled' AND actual_delivery_date IS NULL THEN 1 ELSE 0 END) AS unfulfilled_delivered_orders,
    SUM(CASE WHEN net_amount < 0 THEN 1 ELSE 0 END) AS negative_revenue_orders
FROM orders;

-- Step 3: Validate delivery turnaround times & delay anomalies
SELECT 
    order_status,
    COUNT(*) AS order_count,
    ROUND(AVG(delivery_delay_days), 2) AS avg_delay_days,
    MIN(delivery_delay_days) AS min_delay_days,
    MAX(delivery_delay_days) AS max_delay_days
FROM orders
WHERE order_status != 'Cancelled'
GROUP BY order_status;

-- Step 4: Validate Customer-Order Foreign Key Consistency
SELECT 
    COUNT(o.order_id) AS orphaned_orders
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id
WHERE c.customer_id IS NULL;

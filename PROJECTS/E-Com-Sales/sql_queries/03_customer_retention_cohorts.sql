-- =====================================================================
-- 03: CUSTOMER RETENTION COHORT ANALYSIS
-- Builds monthly cohorts based on first purchase date and tracks
-- retention rate across subsequent months (Month 0, Month 1, ..., Month 12)
-- =====================================================================

WITH customer_first_purchase AS (
    -- Identify the inception cohort month for each customer
    SELECT 
        customer_id,
        MIN(order_date) AS first_order_date,
        strftime('%Y-%m-01', MIN(order_date)) AS cohort_month
    FROM orders
    WHERE order_status != 'Cancelled'
    GROUP BY customer_id
),
customer_orders_normalized AS (
    -- Map each customer's order to their cohort and order month
    SELECT 
        o.customer_id,
        c.cohort_month,
        strftime('%Y-%m-01', o.order_date) AS order_month
    FROM orders o
    JOIN customer_first_purchase c ON o.customer_id = c.customer_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY o.customer_id, c.cohort_month, strftime('%Y-%m-01', o.order_date)
),
cohort_sizes AS (
    -- Calculate total base size of each acquisition cohort
    SELECT 
        cohort_month,
        COUNT(DISTINCT customer_id) AS cohort_size
    FROM customer_first_purchase
    GROUP BY cohort_month
),
cohort_activity AS (
    -- Compute cohort index (number of months since first purchase)
    -- Difference in months = (order_year - cohort_year)*12 + (order_month - cohort_month)
    SELECT 
        con.cohort_month,
        (
            (CAST(strftime('%Y', con.order_month) AS INTEGER) - CAST(strftime('%Y', con.cohort_month) AS INTEGER)) * 12 +
            (CAST(strftime('%m', con.order_month) AS INTEGER) - CAST(strftime('%m', con.cohort_month) AS INTEGER))
        ) AS month_number,
        COUNT(DISTINCT con.customer_id) AS active_retained_customers
    FROM customer_orders_normalized con
    GROUP BY con.cohort_month, month_number
)
SELECT 
    ca.cohort_month,
    cs.cohort_size,
    ca.month_number,
    ca.active_retained_customers,
    ROUND((ca.active_retained_customers * 100.0 / cs.cohort_size), 2) AS retention_rate_pct
FROM cohort_activity ca
JOIN cohort_sizes cs ON ca.cohort_month = cs.cohort_month
WHERE ca.month_number <= 12
ORDER BY ca.cohort_month, ca.month_number;

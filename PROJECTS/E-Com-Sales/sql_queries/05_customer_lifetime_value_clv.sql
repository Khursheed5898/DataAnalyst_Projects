-- =====================================================================
-- 05: CUSTOMER LIFETIME VALUE (CLV) CALCULATION & REGIONAL VARIANCE
-- Computes Historical CLV, Average Order Value (AOV), Purchase Frequency,
-- and compares against Regional Target Benchmarks.
-- =====================================================================

WITH customer_clv_base AS (
    SELECT 
        c.customer_id,
        c.customer_name,
        c.region,
        c.acquisition_channel,
        c.is_churned,
        COUNT(o.order_id) AS total_orders,
        SUM(o.net_amount) AS total_historical_spend,
        SUM(o.profit) AS total_historical_profit,
        AVG(o.net_amount) AS avg_order_value,
        -- Lifespan in months
        MAX(1, CAST((julianday(MAX(o.order_date)) - julianday(MIN(o.order_date))) / 30.44 AS INTEGER)) AS active_lifespan_months
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY c.customer_id, c.customer_name, c.region, c.acquisition_channel, c.is_churned
),
customer_clv_metrics AS (
    SELECT 
        customer_id,
        customer_name,
        region,
        acquisition_channel,
        is_churned,
        total_orders,
        total_historical_spend,
        total_historical_profit,
        avg_order_value,
        active_lifespan_months,
        -- Monthly Purchase Frequency
        ROUND(CAST(total_orders AS REAL) / active_lifespan_months, 2) AS monthly_purchase_rate,
        -- Customer Lifetime Value (Profit Contribution)
        ROUND(total_historical_profit, 2) AS realized_clv
    FROM customer_clv_base
),
regional_clv_summary AS (
    SELECT 
        cm.region,
        dr.regional_manager,
        dr.target_sales_2025,
        COUNT(DISTINCT cm.customer_id) AS total_customers,
        SUM(CASE WHEN cm.is_churned = 1 THEN 1 ELSE 0 END) AS churned_customers,
        ROUND(SUM(CASE WHEN cm.is_churned = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(DISTINCT cm.customer_id), 2) AS churn_rate_pct,
        ROUND(SUM(cm.total_historical_spend), 2) AS actual_revenue,
        ROUND(AVG(cm.total_historical_spend), 2) AS avg_clv_revenue,
        ROUND(AVG(cm.realized_clv), 2) AS avg_clv_profit,
        ROUND(AVG(cm.avg_order_value), 2) AS regional_aov
    FROM customer_clv_metrics cm
    LEFT JOIN dim_regions dr ON cm.region = dr.region
    GROUP BY cm.region, dr.regional_manager, dr.target_sales_2025
)
SELECT 
    region,
    regional_manager,
    total_customers,
    churned_customers,
    churn_rate_pct,
    actual_revenue,
    target_sales_2025,
    -- Regional Sales Variance vs Target
    ROUND(actual_revenue - target_sales_2025, 2) AS sales_variance_dollars,
    ROUND(((actual_revenue - target_sales_2025) / target_sales_2025) * 100.0, 2) AS sales_variance_pct,
    avg_clv_revenue,
    avg_clv_profit,
    regional_aov
FROM regional_clv_summary
ORDER BY actual_revenue DESC;

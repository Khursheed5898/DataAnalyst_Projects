-- =====================================================================
-- 02: SEASONAL REVENUE TRENDS & MOM/YOY GROWTH ANALYSIS
-- Utilizes Common Table Expressions (CTEs) and Window Functions:
-- LAG(), SUM() OVER (ORDER BY ...), AVG() OVER (...)
-- =====================================================================

WITH monthly_sales AS (
    SELECT 
        strftime('%Y-%m', order_date) AS year_month,
        strftime('%Y', order_date) AS sales_year,
        strftime('%m', order_date) AS sales_month,
        COUNT(order_id) AS total_orders,
        COUNT(DISTINCT customer_id) AS active_customers,
        ROUND(SUM(net_amount), 2) AS total_net_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(AVG(net_amount), 2) AS avg_order_value
    FROM orders
    WHERE order_status != 'Cancelled'
    GROUP BY strftime('%Y-%m', order_date)
),
mom_growth_metrics AS (
    SELECT 
        year_month,
        sales_year,
        sales_month,
        total_orders,
        active_customers,
        total_net_revenue,
        total_profit,
        avg_order_value,
        -- Prior month revenue using LAG window function
        LAG(total_net_revenue, 1) OVER (ORDER BY year_month) AS prior_month_revenue,
        -- Running cumulative revenue within the fiscal year
        SUM(total_net_revenue) OVER (PARTITION BY sales_year ORDER BY year_month) AS ytd_cumulative_revenue,
        -- 3-Month Moving Average of Revenue
        ROUND(AVG(total_net_revenue) OVER (ORDER BY year_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS revenue_3mo_moving_avg
    FROM monthly_sales
)
SELECT 
    year_month,
    sales_year,
    sales_month,
    total_orders,
    active_customers,
    total_net_revenue,
    prior_month_revenue,
    ROUND(((total_net_revenue - prior_month_revenue) / prior_month_revenue) * 100.0, 2) AS mom_growth_rate_pct,
    ytd_cumulative_revenue,
    revenue_3mo_moving_avg,
    total_profit,
    ROUND((total_profit / total_net_revenue) * 100.0, 2) AS profit_margin_pct
FROM mom_growth_metrics
ORDER BY year_month;

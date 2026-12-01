-- =====================================================================
-- 04: RFM CUSTOMER SEGMENTATION (RECENCY, FREQUENCY, MONETARY)
-- Uses NTILE(5) Window Functions across 50,000+ transactional records
-- =====================================================================

WITH customer_summary AS (
    SELECT 
        customer_id,
        MAX(order_date) AS last_order_date,
        -- Snapshot date: 2025-12-31
        -- Days since last order
        CAST((julianday('2025-12-31') - julianday(MAX(order_date))) AS INTEGER) AS recency_days,
        COUNT(order_id) AS frequency_orders,
        ROUND(SUM(net_amount), 2) AS monetary_spend,
        ROUND(AVG(net_amount), 2) AS avg_order_value
    FROM orders
    WHERE order_status != 'Cancelled'
    GROUP BY customer_id
),
rfm_scores AS (
    SELECT 
        customer_id,
        recency_days,
        frequency_orders,
        monetary_spend,
        avg_order_value,
        -- Recency: lower recency_days = better score (5 is best)
        NTILE(5) OVER (ORDER BY recency_days DESC) AS r_score,
        -- Frequency: higher frequency = better score (5 is best)
        NTILE(5) OVER (ORDER BY frequency_orders ASC) AS f_score,
        -- Monetary: higher spend = better score (5 is best)
        NTILE(5) OVER (ORDER BY monetary_spend ASC) AS m_score
    FROM customer_summary
),
rfm_segmented AS (
    SELECT 
        customer_id,
        recency_days,
        frequency_orders,
        monetary_spend,
        avg_order_value,
        r_score,
        f_score,
        m_score,
        (CAST(r_score AS TEXT) || CAST(f_score AS TEXT) || CAST(m_score AS TEXT)) AS rfm_score_code,
        CASE 
            WHEN r_score >= 4 AND (f_score + m_score)/2.0 >= 4.0 THEN 'Champions'
            WHEN r_score >= 3 AND (f_score + m_score)/2.0 >= 3.0 THEN 'Loyal Customers'
            WHEN r_score >= 4 AND (f_score + m_score)/2.0 <= 2.0 THEN 'Recent / Promising New'
            WHEN r_score <= 2 AND (f_score + m_score)/2.0 >= 4.0 THEN 'At Risk / High-Value Lapsed'
            WHEN r_score <= 2 AND (f_score + m_score)/2.0 <= 2.0 THEN 'Lost / Low-Value Inactive'
            WHEN r_score = 3 AND (f_score + m_score)/2.0 = 2.0 THEN 'Needs Attention'
            ELSE 'Potential Loyalists'
        END AS rfm_segment
    FROM rfm_scores
)
-- Aggregate Segment Metrics for Executive Reporting
SELECT 
    rfm_segment,
    COUNT(*) AS total_customers,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM rfm_segmented), 2) AS customer_share_pct,
    ROUND(AVG(recency_days), 1) AS avg_recency_days,
    ROUND(AVG(frequency_orders), 1) AS avg_order_frequency,
    ROUND(AVG(monetary_spend), 2) AS avg_total_spend,
    ROUND(SUM(monetary_spend), 2) AS segment_total_revenue,
    ROUND(SUM(monetary_spend) * 100.0 / (SELECT SUM(monetary_spend) FROM rfm_segmented), 2) AS revenue_share_pct
FROM rfm_segmented
GROUP BY rfm_segment
ORDER BY segment_total_revenue DESC;

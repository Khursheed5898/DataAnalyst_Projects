-- =====================================================================
-- 06: CHURN DRIVERS: ORDER FREQUENCY, DISCOUNT TIERS & DELIVERY DELAYS
-- Directly investigates the 3 core business hypotheses:
-- 1. Does order frequency correlate inversely with churn?
-- 2. Are high discount tier shoppers at higher risk of churn?
-- 3. What is the impact of delivery delay days on customer churn rate?
-- =====================================================================

-- Part A: Churn Rate by Customer Order Frequency Tier
WITH customer_frequency AS (
    SELECT 
        c.customer_id,
        c.is_churned,
        COUNT(o.order_id) AS total_orders,
        CASE 
            WHEN COUNT(o.order_id) = 1 THEN '1 Order (One-Time Buyer)'
            WHEN COUNT(o.order_id) = 2 THEN '2 Orders (Low Repeat)'
            WHEN COUNT(o.order_id) BETWEEN 3 AND 5 THEN '3-5 Orders (Moderate)'
            ELSE '6+ Orders (Power Buyer)'
        END AS frequency_bucket
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY c.customer_id, c.is_churned
)
SELECT 
    frequency_bucket,
    COUNT(*) AS total_customers,
    SUM(is_churned) AS churned_customers,
    ROUND(SUM(is_churned) * 100.0 / COUNT(*), 2) AS churn_rate_pct,
    ROUND((100.0 - (SUM(is_churned) * 100.0 / COUNT(*))), 2) AS retention_rate_pct
FROM customer_frequency
GROUP BY frequency_bucket
ORDER BY total_customers DESC;

-- Part B: Churn Rate by Dominant Discount Tier
WITH customer_discounts AS (
    SELECT 
        c.customer_id,
        c.is_churned,
        ROUND(AVG(o.discount_percent), 3) AS avg_discount_pct,
        CASE 
            WHEN AVG(o.discount_percent) = 0 THEN '1. Full Price (0% Discount)'
            WHEN AVG(o.discount_percent) <= 0.10 THEN '2. Low Discount (1-10%)'
            WHEN AVG(o.discount_percent) <= 0.25 THEN '3. Medium Discount (11-25%)'
            ELSE '4. High Discount (>25% Discount Hunters)'
        END AS customer_discount_tier
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY c.customer_id, c.is_churned
)
SELECT 
    customer_discount_tier,
    COUNT(*) AS total_customers,
    SUM(is_churned) AS churned_customers,
    ROUND(SUM(is_churned) * 100.0 / COUNT(*), 2) AS churn_rate_pct,
    ROUND(AVG(avg_discount_pct) * 100, 1) AS actual_avg_discount_pct
FROM customer_discounts
GROUP BY customer_discount_tier
ORDER BY customer_discount_tier;

-- Part C: Impact of Delivery Delays on Customer Churn
WITH customer_delivery_experience AS (
    SELECT 
        c.customer_id,
        c.is_churned,
        COUNT(o.order_id) AS total_orders,
        SUM(o.is_delayed) AS delayed_orders,
        ROUND(AVG(o.delivery_delay_days), 1) AS avg_delivery_delay_days,
        CASE 
            WHEN SUM(o.is_delayed) = 0 THEN '0 Delayed Orders (Flawless)'
            WHEN SUM(o.is_delayed) = 1 THEN '1 Delayed Order (Minor Friction)'
            WHEN SUM(o.is_delayed) = 2 THEN '2 Delayed Orders (High Friction)'
            ELSE '3+ Delayed Orders (Severe Service Failure)'
        END AS delay_experience_tier
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY c.customer_id, c.is_churned
)
SELECT 
    delay_experience_tier,
    COUNT(*) AS total_customers,
    SUM(is_churned) AS churned_customers,
    ROUND(SUM(is_churned) * 100.0 / COUNT(*), 2) AS churn_rate_pct,
    ROUND(AVG(avg_delivery_delay_days), 2) AS avg_delay_days
FROM customer_delivery_experience
GROUP BY delay_experience_tier
ORDER BY delay_experience_tier;

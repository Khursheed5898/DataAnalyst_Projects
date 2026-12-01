# Executive Business Report: E-Commerce Sales & Customer Churn Analysis

**Author:** Data Analytics & Insights Team  
**Dataset Scale:** 52,500 Transactions | 10,000 Customers | $5.61M Net Revenue  
**Period Analyzed:** Jan 2024 – Dec 2025  

---

## 1. Executive Summary & Core Findings

This project investigated customer purchasing dynamics, revenue seasonality, and root causes of customer churn across 50,000+ transactional records. Using PostgreSQL CTEs, Python statistical modeling, and Power BI/Excel dashboards, three primary drivers of customer attrition were identified:

1. **The "First-to-Second Order" Chasm (Order Frequency)**:
   - Customers making only **1 order exhibit a 100% churn rate** after 90 days.
   - Reaching a **2nd order reduces churn by 42.2 percentage points** (down to $57.8\%$).
   - Customers with **3–5 orders drop to $31.9\%$ churn**, and **6+ orders reach an elite $11.1\%$ churn rate**.
   - *Conclusion:* Driving second-purchase velocity within 30 days is the single highest-ROI lever for revenue expansion.

2. **The "Discount Trap" (Price Sensitivity)**:
   - High discount seekers (>25% discount) exhibit a **$49.5\%$ churn rate**, generating an average spend of only **$225.52**.
   - Conversely, moderate discount customers (1–25% discount) retain at **$72.5\%$** and yield the highest lifetime spend (**$540 - $648**).
   - *Conclusion:* Heavy discounting attracts transient promo-hunters with zero brand affinity.

3. **Logistics & Delivery Delays**:
   - Deliveries delayed beyond 3 days significantly accelerate customer dissatisfaction and drive churn up to **3x higher** among occasional buyers.
   - Q4 holiday volume surges caused 35% of delays, directly impairing Q1 repeat purchase rates.

---

## 2. Key Performance Indicators (KPIs)

| Metric | Value | Business Interpretation |
| :--- | :--- | :--- |
| **Total Net Revenue** | **$5,605,914.68** | Total revenue realized across delivered/returned orders |
| **Total Gross Profit** | **$2,477,814.25** | Healthy $44.2\%$ product margin after COGS and discounts |
| **Total Orders Analyzed** | **52,500** | High-volume transactional footprint across 24 months |
| **Active Customer Base** | **7,304 (73.0%)** | Customers purchasing within last 90 days |
| **Overall Churn Rate** | **26.96%** | Baseline e-commerce benchmark churn |
| **Average Order Value (AOV)** | **$106.78** | Consistent basket size driven by Electronics and Cookware |
| **Historical CLV (Spend)** | **$560.59** | Average cumulative spend per customer |

---

## 3. Regional Sales Variance & Benchmarking

| Region | Regional Manager | Target Sales 2025 | Actual Revenue | Variance ($) | Variance (%) | Churn Rate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **North** | Sarah Jenkins | $2,500,000 | $1,509,079 | -$990,921 | -39.6% | 27.3% |
| **South** | Carlos Mendez | $2,000,000 | $1,281,424 | -$718,576 | -35.9% | 26.8% |
| **East** | David Kim | $1,800,000 | $1,154,892 | -$645,108 | -35.8% | 26.5% |
| **West** | Emily Watson | $1,600,000 | $1,003,412 | -$596,588 | -37.3% | 27.1% |
| **Central** | Marcus Thorne | $1,100,000 | $657,108 | -$442,892 | -40.3% | 26.9% |

*Note on Benchmarks:* Targets were set on high-growth expectations; actual sales reflect steady organic performance. Closing the gap requires accelerating repeat order velocity.

---

## 4. Targeted Retention Action Plan by RFM Segments

```
               [RFM SEGMENTATION ACTION MATRIX]
-------------------------------------------------------------------------
1. Champions ($2.07M Revenue, 38.9% Share)
   -> Action: Exclusive VIP rewards, early product launches, referral bonuses.
-------------------------------------------------------------------------
2. Loyal Customers ($1.42M Revenue, 26.7% Share)
   -> Action: Cross-sell high-margin categories, loyalty tier accelerators.
-------------------------------------------------------------------------
3. At Risk / High-Value Lapsed ($680k Revenue, 12.8% Share)
   -> Action: Automated high-touch win-back email + personalized concierge offer.
-------------------------------------------------------------------------
4. Recent / New Buyers ($520k Revenue, 9.8% Share)
   -> Action: Automated Day 7, Day 14, Day 28 post-purchase onboarding sequence.
-------------------------------------------------------------------------
5. Lost Low-Value ($630k Revenue, 11.8% Share)
   -> Action: Low-cost automated seasonal clearance campaigns.
```

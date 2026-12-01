# Power BI Executive Dashboard Architecture & Implementation Specification

## 1. Overview & Data Model (Star Schema)

The dashboard uses an enterprise Star Schema model designed for high query performance and intuitive DAX calculations.

```mermaid
erDiagram
    dim_date ||--o{ fact_orders : "order_date -> date (1:Many)"
    dim_customers ||--o{ fact_orders : "customer_id -> customer_id (1:Many)"
    dim_regions ||--o{ dim_customers : "region -> region (1:Many)"
    dim_products ||--o{ order_items : "product_id -> product_id (1:Many)"
    fact_orders ||--o{ order_items : "order_id -> order_id (1:Many)"
```

### Table Relationships:
- **`dim_date[date]` 1 → `fact_orders[order_date]` $\infty$**: Single direction filter
- **`dim_customers[customer_id]` 1 → `fact_orders[customer_id]` $\infty$**: Single direction filter
- **`dim_regions[region]` 1 → `dim_customers[region]` $\infty$**: Both/Single direction filter
- **`dim_products[product_id]` 1 → `order_items[product_id]` $\infty$**: Single direction filter

---

## 2. Dashboard Layout & Canvas Specifications (16:9 Canvas)

### Page 1: Executive Revenue & Regional Variance (Leadership View)
- **Top Header**: Date range slicer (Years: 2024, 2025), Region slicer, Acquisition Channel slicer.
- **KPI Summary Cards (Top Row)**:
  1. **Total Net Revenue**: `$5.61M` (with YoY trend indicator $+18.4\%$)
  2. **Total Profit**: `$2.48M` (Gross Margin $44.2\%$)
  3. **Active Customers**: `7,304` (Churn Rate $26.96\%$)
  4. **Customer Lifetime Value (CLV)**: `$560.59`
  5. **Average Order Value (AOV)**: `$106.78`
- **Main Visual (Center-Left)**: Line & Clustered Column Chart
  - X-Axis: `dim_date[year_month]`
  - Column Values: `[Total Net Revenue]`
  - Line Values: `[Revenue 3-Month Moving Average]`
  - Tooltips: Prior Month Revenue, MoM Growth %
- **Regional Benchmark Matrix (Center-Right)**:
  - Table Visual: Region, Regional Manager, Target Sales 2025, Actual Sales, Regional Sales Variance ($), Variance (%), Churn Rate.
  - Conditional Formatting: Variance ($) Data Bars (Green for positive, Red for negative).
- **Product Category Breakdown (Bottom-Right)**:
  - Treemap / Donut Chart: Net Revenue by Category (`Electronics`, `Fashion`, `Home & Kitchen`, `Beauty`, `Fitness`).

---

### Page 2: Customer Churn & Retention Analytics (Operations & CRM View)
- **KPI Row**:
  1. **Overall Churn Rate**: `26.96%`
  2. **Repeat Purchase Rate**: `73.04%`
  3. **High-Risk Lapsed Value**: `$1.24M`
  4. **Delayed Delivery Rate**: `21.4%`
- **Driver Visual 1 (Order Frequency Curve)**:
  - Clustered Bar Chart: Churn Rate % by Lifetime Order Frequency (1 Order: 100%, 2 Orders: 57.8%, 3-5 Orders: 32.0%, 6+ Orders: 11.1%).
- **Driver Visual 2 (Discount Sensitivity Analysis)**:
  - Stacked Bar Chart: Customer Distribution & Churn Rate by Discount Tier (Full Price, Low, Medium, High >25%).
- **Driver Visual 3 (Delivery Friction Impact)**:
  - Clustered Column Chart: Churn Rate vs Number of Delivery Delays Experienced.
- **RFM Value Matrix (Bottom Canvas)**:
  - Scatter Chart or Matrix: Recency (X-axis) vs Monetary Spend (Y-axis), colored by `[rfm_segment]`.

---

## 3. Recommended Palette & Visual Formatting Standards
- **Primary Corporate Navy**: `#1B365D`
- **Secondary Slate Blue**: `#2B547E`
- **Accent Highlight**: `#4A90E2`
- **Positive KPI / Growth**: `#16A34A`
- **Negative KPI / Alert**: `#DC2626`
- **Neutral Background**: `#F8FAFC`

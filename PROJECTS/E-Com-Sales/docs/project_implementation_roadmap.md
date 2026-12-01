# Project Implementation & Tracking Plan: E-Commerce Sales & Customer Churn Analysis

This document outlines the end-to-end framework to track, execute, and present this portfolio project.

---

## 1. Project Phase Tracker

```
[Phase 1: Architecture & Data Generation]  ---> COMPLETED [✔]
    ├── Define relational schema & business requirements
    ├── Generate 50,000+ realistic transaction records
    └── Validate integrity, distributions & seasonality

[Phase 2: Database & Advanced SQL Analysis] ---> COMPLETED [✔]
    ├── Ingest into PostgreSQL / SQLite database
    ├── Implement CTEs, Joins & Window Functions
    ├── Compute Monthly Seasonality & Moving Averages
    ├── Build Customer Retention Cohort Matrix
    └── Run RFM Customer Value Segmentation

[Phase 3: Python EDA & Statistical Driver Analysis] ---> COMPLETED [✔]
    ├── Quantify Order Frequency vs Churn Rate
    ├── Evaluate Discount Tier Sensitivity vs Churn
    ├── Analyze Delivery Delays & Service Friction Impact
    └── Run Feature Importance & Odds Ratio Modeling

[Phase 4: Executive Dashboards (Excel & Power BI)] ---> COMPLETED [✔]
    ├── Build multi-tab Excel Workbook with KPI cards
    ├── Define Star Schema & DAX measures repository
    └── Detail layout specifications for Power BI

[Phase 5: Executive Reporting & Documentation] ---> COMPLETED [✔]
    ├── Publish Data Dictionary & ER Diagrams
    ├── Formulate RFM-driven retention strategies
    └── Prepare GitHub README & portfolio deliverables
```

---

## 2. Key Checkpoints & How to Track Progress

| Step # | Milestone | Key Artifact Produced | Verification Criteria | Status |
| :---: | :--- | :--- | :--- | :---: |
| **1.1** | Schema Design | `database/schema_postgresql.sql` | Fully normalized tables, constraints, foreign keys | Done |
| **1.2** | Data Generation | `data/raw/*.csv` | 52,500 orders, 10k customers, realistic seasonality | Done |
| **2.1** | DB Loading | `database/ecommerce_sales.db` | All tables ingested, views and indexes created | Done |
| **2.2** | SQL Queries | `sql_queries/*.sql` | All 6 queries execute with CTEs & window functions | Done |
| **3.1** | Python EDA | `python_eda/churn_driver_eda.py` | Quantified churn rates across frequency, promo, delays | Done |
| **3.2** | Visualization | `visualizations/*.png` | 7 high-res charts (cohort heatmap, moving avg, etc.) | Done |
| **4.1** | Excel Dashboard | `dashboards/*.xlsx` | Formatted KPI cards, variance tables, and styling | Done |
| **4.2** | Power BI Model | `dashboards/*.dax`, `*.md` | Star schema, 18 DAX formulas, layout specs | Done |
| **5.1** | Report & Repo | `README.md`, `reports/*.md` | Complete documentation ready for recruiters & hiring managers | Done |

---

## 3. Interview Talking Points & Narrative Structure

When presenting this project in a data analyst interview:
1. **Context & Problem**: "I wanted to uncover what causes customers in a high-volume e-commerce company ($5.6M revenue) to stop buying, and how marketing and operations can intervene before churn occurs."
2. **Technical Depth (SQL)**: "I used PostgreSQL Common Table Expressions (CTEs) and Window Functions like `LAG()`, running sums, and `NTILE(5)` to build a customer retention cohort matrix and calculate RFM segments."
3. **Statistical Insight (Python)**: "Using Pandas, I discovered that the drop-off from 1 to 2 orders has a 100% churn rate after 90 days. More critically, delivery delays over 3 days increased customer churn threefold, showing that operational delivery issues directly destroy customer lifetime value."
4. **Business Impact (Excel / Power BI)**: "I built an executive dashboard tracking regional sales variance against 2025 revenue targets and formulated tailored retention playbooks for each RFM cohort, protecting over $1.2M in at-risk revenue."

# 📊 E-Commerce Sales & Customer Churn Analysis

[![SQL - PostgreSQL](https://img.shields.io/badge/SQL-PostgreSQL-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Python - Pandas & Seaborn](https://img.shields.io/badge/Python-Pandas%20%7C%20Seaborn-3776AB?logo=python&logoColor=white)](https://pandas.pydata.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Excel](https://img.shields.io/badge/Microsoft%20Excel-Executive%20Dashboard-217346?logo=microsoftexcel&logoColor=white)](https://products.office.com/excel)
[![License - MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An end-to-end Data Analytics portfolio project analyzing **52,500+ transactional records**, **$5.61M in revenue**, and **10,000 customers** to uncover seasonal revenue trends, retention cohorts, and root causes of customer churn.

---

## 📌 Executive Summary & Key Highlights
- **PostgreSQL / SQL Analytics:** Queried and cleaned **52,500+ records** using CTEs, joins, and window functions (`LAG()`, `NTILE()`, running sums) to uncover monthly seasonality, cohort retention over 12 months, and RFM value segments.
- **Python Exploratory Data Analysis:** Analyzed churn drivers across **order frequency**, **discount tiers**, and **delivery delays** in Python (Pandas, Seaborn), establishing statistical odds ratios.
- **Executive Dashboarding:** Built an **Executive Excel Dashboard** and designed a **Power BI Star Schema** model with **18 custom DAX measures** tracking CLV, churn rate, and regional sales variance against 2025 targets.

---

## 🔍 Core Analytical Findings

| Finding | Metric / Insight | Strategic Business Action |
| :--- | :--- | :--- |
| **1. The Single-Order Chasm** | Customers with only **1 order exhibit a 100% churn rate** after 90 days. Placing a 2nd order drops churn to **57.8%**, and 6+ orders drops churn to **11.1%**. | Implement an automated Day-7 / Day-14 post-purchase email onboarding sequence with a 15% 2nd-order coupon. |
| **2. The Heavy Discount Trap** | Shoppers receiving **>25% discount churn at 49.5%** with low lifetime spend ($225). Moderate discount shoppers retain at **72.5%** ($542-$648 spend). | Eliminate indiscriminate site-wide deep discounting; reserve >25% promotions strictly for clearing obsolete inventory. |
| **3. Delivery Delay Friction** | Experiencing **>3 days delivery delay triples customer churn risk**, with logistics bottlenecks most severe during Q4 holiday volume surges. | Establish automated SMS delay alerts and issue a $10 apology voucher for late orders to salvage retention. |
| **4. Regional Target Gaps** | North ($1.51M actual vs $2.5M target) and South ($1.28M vs $2.0M target) are primary revenue drivers but require improved repeat order frequency. | Empower regional managers with targeted RFM retention campaigns. |

---

## 🏗️ Analytics Architecture & Power BI Star Schema

End-to-end data pipeline from synthetic transactional generation (`52,500` orders / `10,000` customers) through PostgreSQL/SQLite modeling, Python statistical EDA, and executive BI dashboards:
![Analytics Architecture and Power BI Star Schema](visualizations/10_powerbi_star_schema_architecture.png)

---

## 📊 Executive Dashboards (Excel & Power BI)

### Executive Excel Workbook (`dashboards/Ecommerce_Executive_Dashboard.xlsx`)
A 3-tab formatted Excel workbook covering Executive KPIs, Regional Target Variance, Churn Drivers, and RFM Retention Playbooks:
![Executive Excel Dashboard Preview](visualizations/09_excel_executive_dashboard_preview.png)

### Power BI Executive Dashboard Preview (`18 DAX Measures` + Star Schema)
Leadership & CRM Retention View built from `data/processed/powerbi_star_schema/` and `dashboards/powerbi_dax_measures.dax`:
![Power BI Executive Dashboard Preview](visualizations/11_powerbi_executive_dashboard_mockup.png)

---

## 📈 Visualizations & Insights

### 1. Seasonal Revenue Trends & 3-Month Moving Average
Uncovering Q4 holiday spikes (November Black Friday / December Christmas) vs mid-year dips:
![Seasonal Revenue Trends](visualizations/01_seasonal_revenue_trends.png)

### 2. Customer Retention Cohort Heatmap
Monthly cohort retention matrix tracking customer activity from Month 0 to Month 12:
![Customer Retention Cohorts](visualizations/02_cohort_retention_heatmap.png)

### 3. Regional Revenue Performance vs 2025 Target Benchmarks
Comparing actual realized net revenue against 2025 regional targets across all 5 markets:
![Regional Revenue vs 2025 Target](visualizations/08_regional_sales_vs_target.png)

### 4. Root Cause Churn Drivers
Comparing churn across order frequency, discount tiers, and delivery delay experience:
| Order Frequency vs Churn | Discount Tiers vs Churn | Delivery Delays vs Churn |
| :---: | :---: | :---: |
| ![Frequency](visualizations/03_churn_by_order_frequency.png) | ![Discounts](visualizations/04_churn_by_discount_tier.png) | ![Delays](visualizations/05_churn_by_delivery_delays.png) |

### 5. RFM Customer Segmentation & Feature Importance
| RFM Customer Segments | Churn Driver Relative Importance |
| :---: | :---: |
| ![RFM Segments](visualizations/06_rfm_customer_segments.png) | ![Feature Importance](visualizations/07_churn_drivers_feature_importance.png) |

---

## 📂 Repository Structure

```
├── data/
│   ├── raw/                              # Raw transactional CSVs (customers, products, orders, items)
│   └── processed/
│       ├── clean_ecommerce_analytics.csv # Consolidated analytics dataset
│       └── powerbi_star_schema/          # Dim & Fact tables for Power BI model
├── database/
│   ├── schema_postgresql.sql             # Production PostgreSQL DDL schema & views
│   ├── ecommerce_sales.db                # SQLite database with all tables ingested & indexed
│   └── load_data.py                      # Automated database loader script
├── sql_queries/
│   ├── 01_data_cleaning_and_validation.sql
│   ├── 02_seasonal_revenue_trends.sql    # CTEs, LAG(), running totals, MoM growth
│   ├── 03_customer_retention_cohorts.sql # Cohort retention matrix (Month 0 to Month 12)
│   ├── 04_rfm_segmentation.sql           # NTILE(5) scoring and RFM segment assignment
│   ├── 05_customer_lifetime_value_clv.sql# Historical CLV & regional target variance
│   └── 06_churn_drivers_and_delivery_delays.sql
├── python_eda/
│   ├── churn_driver_eda.py               # Statistical churn analysis & odds ratios
│   ├── generate_visuals.py               # Generates publication-quality EDA & regional charts
│   └── generate_dashboard_previews.py    # Generates Excel, Star Schema & Power BI preview images
├── visualizations/                       # 11 exported high-res PNG charts & dashboard previews
├── dashboards/
│   ├── Ecommerce_Executive_Dashboard.xlsx# Styled multi-tab Excel workbook with KPI cards
│   ├── generate_excel_dashboard.py       # Automated OpenPyXL dashboard generator
│   ├── powerbi_dax_measures.dax          # 18 production DAX formulas
│   └── powerbi_dashboard_specification.md# Star schema & visual canvas guidelines
├── reports/
│   └── executive_churn_and_retention_report.md
├── docs/
│   ├── data_dictionary.md                # Full schema data dictionary
│   ├── interview_preparation_mastery_guide.md
│   └── project_implementation_roadmap.md # Step-by-step implementation guide
├── scripts/
│   ├── generate_dataset.py               # Synthetic 52,500+ order generator
│   └── test_sql_queries.py               # Automated SQL query execution tester
├── LICENSE                               # MIT License
└── requirements.txt
```

---

## 🚀 How to Run & Reproduce

### 1. Clone & Set Up Environment
```bash
git clone https://github.com/Khursheed5898/DataAnalyst_Projects.git
cd "DataAnalyst_Projects/PROJECTS/E-Com-Sales"
python -m pip install -r requirements.txt
```

### 2. Generate Dataset & Ingest Database
```bash
# Generate 52,500+ transaction records
python scripts/generate_dataset.py

# Ingest into SQLite / PostgreSQL
python database/load_data.py
```

### 3. Run and Validate SQL Queries
```bash
python scripts/test_sql_queries.py
```

### 4. Execute Python EDA & Generate Visuals
```bash
python python_eda/churn_driver_eda.py
python python_eda/generate_visuals.py
python python_eda/generate_dashboard_previews.py
```

### 5. Generate Excel Executive Dashboard
```bash
python dashboards/generate_excel_dashboard.py
```

---

## 🛠 Tech Stack
- **Database / SQL:** PostgreSQL, SQLite (CTEs, Window Functions, Views, Indexes)
- **Python:** Pandas, NumPy, Matplotlib, Seaborn
- **Business Intelligence & Dashboards:** Microsoft Excel (OpenPyXL, KPI cards, formatted tables), Power BI (Star Schema, DAX)

---

## 👤 Author & Connect
- **Developer:** [Khursheed Alam](https://khursheed4k.vercel.app)
- **Portfolio:** [khursheed4k.vercel.app](https://khursheed4k.vercel.app)
- **GitHub:** [@Khursheed5898](https://github.com/Khursheed5898)

---

## 📄 License
This project is open-source under the [MIT License](LICENSE).

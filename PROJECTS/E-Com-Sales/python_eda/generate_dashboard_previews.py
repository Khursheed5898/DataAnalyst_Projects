"""
Dashboard Previews & Architecture Diagram Generator
Generates publication-quality working visual previews for GitHub documentation:
1. 09_excel_executive_dashboard_preview.png  (Live snapshot of Ecommerce_Executive_Dashboard.xlsx)
2. 10_powerbi_star_schema_architecture.png   (End-to-End Pipeline & Power BI Star Schema ER Diagram)
3. 11_powerbi_executive_dashboard_mockup.png (16:9 Power BI Executive Dashboard populated with live data)
"""

import os
os.environ['MPLCONFIGDIR'] = os.path.abspath('data/.mpl')
os.makedirs(os.environ['MPLCONFIGDIR'], exist_ok=True)

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd

os.makedirs('visualizations', exist_ok=True)
print("[*] Loading live datasets for dashboard & architecture previews...")

df_orders = pd.read_csv('data/raw/orders.csv')
df_customers = pd.read_csv('data/raw/customers.csv')
df_products = pd.read_csv('data/raw/products.csv')
df_items = pd.read_csv('data/raw/order_items.csv')
df_regions = pd.read_csv('data/processed/powerbi_star_schema/dim_regions.csv')
df_freq = pd.read_csv('reports/churn_by_order_frequency.csv')
df_disc = pd.read_csv('reports/churn_by_discount_tier.csv')

valid_orders = df_orders[df_orders['order_status'] != 'Cancelled'].copy()
valid_orders['order_date_dt'] = pd.to_datetime(valid_orders['order_date'])

# Core KPIs
total_rev = valid_orders['net_amount'].sum()
total_profit = valid_orders['profit'].sum()
gross_margin = (total_profit / total_rev) * 100
total_orders_cnt = len(valid_orders)
avg_order_val = valid_orders['net_amount'].mean()
total_customers_cnt = len(df_customers)
active_customers_cnt = int((df_customers['is_churned'] == 0).sum())
overall_churn_rate = df_customers['is_churned'].mean() * 100
overall_clv_rev = df_customers['total_spent'].mean()

# Regional metrics
reg_actuals = valid_orders.merge(df_customers[['customer_id', 'region']], on='customer_id')
reg_grp = reg_actuals.groupby('region', as_index=False).agg(
    actual_rev=('net_amount', 'sum'),
    cust_cnt=('customer_id', 'nunique')
)
reg_cust = df_customers.groupby('region', as_index=False).agg(
    churn_rate=('is_churned', 'mean'),
    avg_clv=('total_spent', 'mean')
)
reg_merged = df_regions.merge(reg_grp, on='region').merge(reg_cust, on='region')
reg_merged['variance_dollars'] = reg_merged['actual_rev'] - reg_merged['target_sales_2025']
reg_merged['variance_pct'] = (reg_merged['variance_dollars'] / reg_merged['target_sales_2025']) * 100
reg_merged = reg_merged.sort_values('actual_rev', ascending=False).reset_index(drop=True)

# RFM summary
rfm_grp = df_customers.groupby('rfm_segment', as_index=False).agg(
    customer_cnt=('customer_id', 'count'),
    churn_rate=('is_churned', 'mean'),
    total_spend=('total_spent', 'sum'),
    avg_clv=('total_spent', 'mean')
).sort_values('total_spend', ascending=False).reset_index(drop=True)


def draw_rounded_box(ax, x, y, w, h, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.2, radius=0.008):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw,
        transform=ax.transAxes, zorder=2
    )
    ax.add_patch(box)
    return box


# =====================================================================
# IMAGE 09: EXECUTIVE EXCEL DASHBOARD WORKBOOK PREVIEW
# =====================================================================
print("[*] Rendering 09_excel_executive_dashboard_preview.png...")
fig = plt.figure(figsize=(16, 9.5), dpi=220, facecolor='#EEF2F6')
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

# Top Excel Window Header Bar
ax.add_patch(patches.Rectangle((0, 0.945), 1, 0.055, facecolor='#1B5E20', transform=ax.transAxes, zorder=1))
ax.text(0.02, 0.972, "Microsoft Excel  |  Ecommerce_Executive_Dashboard.xlsx", color='white',
        fontsize=12.5, fontweight='bold', va='center', transform=ax.transAxes, zorder=3)
ax.text(0.98, 0.972, "3 Formatted Tabs  |  Live OpenPyXL Workbook", color='#D1FAE5',
        fontsize=10, va='center', ha='right', transform=ax.transAxes, zorder=3)

# Workbook Banner
ax.add_patch(patches.Rectangle((0.02, 0.865), 0.96, 0.06, facecolor='#1B365D', transform=ax.transAxes, zorder=2))
ax.text(0.50, 0.903, "E-COMMERCE EXECUTIVE SALES & CUSTOMER RETENTION DASHBOARD", color='white',
        fontsize=14, fontweight='bold', ha='center', va='center', transform=ax.transAxes, zorder=3)
ax.text(0.50, 0.876, "Executive Metrics, CLV Tracking, Regional Performance & Churn Prevention Insights", color='#DBEAFE',
        fontsize=9.5, style='italic', ha='center', va='center', transform=ax.transAxes, zorder=3)

# KPI Cards Row
kpi_items = [
    ("TOTAL NET REVENUE", f"${total_rev:,.0f}"),
    ("GROSS PROFIT", f"${total_profit:,.0f}"),
    ("TOTAL ORDERS", f"{total_orders_cnt:,}"),
    ("AVG ORDER VALUE", f"${avg_order_val:.2f}"),
    ("CHURN RATE", f"{overall_churn_rate:.1f}%"),
    ("AVG CLV (SPEND)", f"${overall_clv_rev:,.0f}")
]
card_w = 0.148
gap = 0.014
start_x = 0.02
for idx, (label, val) in enumerate(kpi_items):
    cx = start_x + idx * (card_w + gap)
    draw_rounded_box(ax, cx, 0.755, card_w, 0.09, facecolor='#F0F4F8', edgecolor='#94A3B8', lw=1.0, radius=0.006)
    ax.text(cx + card_w / 2, 0.822, label, fontsize=8, fontweight='bold', color='#475569',
            ha='center', va='center', transform=ax.transAxes, zorder=3)
    ax.text(cx + card_w / 2, 0.783, val, fontsize=14, fontweight='bold', color='#1B365D',
            ha='center', va='center', transform=ax.transAxes, zorder=3)

# Table 1: Sheet 1 Regional Sales Variance
draw_rounded_box(ax, 0.02, 0.455, 0.96, 0.28, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.1, radius=0.006)
ax.text(0.032, 0.713, "SHEET 1: REGIONAL SALES VARIANCE & BENCHMARK PERFORMANCE (2025)",
        fontsize=10.5, fontweight='bold', color='#1B365D', va='center', transform=ax.transAxes, zorder=3)

cols_s1 = ["Region", "Regional Manager", "2025 Target", "Actual Revenue", "Variance ($)", "Variance (%)", "Customers", "Churn Rate", "Avg CLV"]
xs_s1 = [0.032, 0.125, 0.265, 0.375, 0.490, 0.600, 0.700, 0.800, 0.895]
ax.add_patch(patches.Rectangle((0.03, 0.658), 0.94, 0.036, facecolor='#1B365D', transform=ax.transAxes, zorder=3))
for x_pos, cname in zip(xs_s1, cols_s1):
    ax.text(x_pos, 0.676, cname, color='white', fontsize=8.5, fontweight='bold', va='center', transform=ax.transAxes, zorder=4)

for r_i, row in reg_merged.iterrows():
    ry = 0.625 - r_i * 0.030
    bg = '#F8FAFC' if r_i % 2 == 1 else '#FFFFFF'
    ax.add_patch(patches.Rectangle((0.03, ry - 0.013), 0.94, 0.029, facecolor=bg, edgecolor='#E2E8F0', lw=0.5, transform=ax.transAxes, zorder=2))
    vals = [
        row['region'],
        row['regional_manager'],
        f"${row['target_sales_2025']:,.0f}",
        f"${row['actual_rev']:,.0f}",
        f"${row['variance_dollars']:,.0f}",
        f"{row['variance_pct']:.1f}%",
        f"{int(row['cust_cnt']):,}",
        f"{row['churn_rate']*100:.1f}%",
        f"${row['avg_clv']:,.0f}",
    ]
    for c_i, (x_pos, v) in enumerate(zip(xs_s1, vals)):
        color = '#DC2626' if c_i in (4, 5) else '#1E293B'
        weight = 'bold' if c_i in (0, 4, 5) else 'normal'
        ax.text(x_pos, ry, v, color=color, fontsize=8.5, fontweight=weight, va='center', transform=ax.transAxes, zorder=4)

# Total row
ry_tot = 0.625 - len(reg_merged) * 0.030
ax.add_patch(patches.Rectangle((0.03, ry_tot - 0.014), 0.94, 0.030, facecolor='#E2E8F0', edgecolor='#1B365D', lw=0.8, transform=ax.transAxes, zorder=2))
tot_target = reg_merged['target_sales_2025'].sum()
tot_actual = reg_merged['actual_rev'].sum()
tot_var = tot_actual - tot_target
tot_var_pct = (tot_var / tot_target) * 100
tot_vals = [
    "Total / Avg", "All 5 Markets", f"${tot_target:,.0f}", f"${tot_actual:,.0f}",
    f"${tot_var:,.0f}", f"{tot_var_pct:.1f}%", f"{int(reg_merged['cust_cnt'].sum()):,}",
    f"{reg_merged['churn_rate'].mean()*100:.1f}%", f"${reg_merged['avg_clv'].mean():,.0f}"
]
for x_pos, v in zip(xs_s1, tot_vals):
    ax.text(x_pos, ry_tot, v, color='#0F172A', fontsize=8.5, fontweight='bold', va='center', transform=ax.transAxes, zorder=4)

# Bottom Left: Sheet 2 Churn Drivers Summary
draw_rounded_box(ax, 0.02, 0.065, 0.45, 0.37, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.1, radius=0.006)
ax.text(0.032, 0.415, "SHEET 2: CHURN & RETENTION DRIVERS", fontsize=10.5, fontweight='bold', color='#1B365D', va='center', transform=ax.transAxes, zorder=3)

ax.add_patch(patches.Rectangle((0.03, 0.365), 0.43, 0.032, facecolor='#2B547E', transform=ax.transAxes, zorder=3))
s2_cols = ["Order Frequency", "Customers", "Churned", "Churn %", "Avg Spend"]
s2_xs = [0.036, 0.165, 0.245, 0.318, 0.390]
for x_pos, cname in zip(s2_xs, s2_cols):
    ax.text(x_pos, 0.381, cname, color='white', fontsize=8, fontweight='bold', va='center', transform=ax.transAxes, zorder=4)

for idx, r in df_freq.iterrows():
    ry = 0.338 - idx * 0.028
    ax.add_patch(patches.Rectangle((0.03, ry - 0.012), 0.43, 0.027, facecolor='#F8FAFC' if idx % 2 else '#FFFFFF', edgecolor='#E2E8F0', lw=0.4, transform=ax.transAxes, zorder=2))
    vals = [r['freq_bucket'], f"{int(r['total_customers']):,}", f"{int(r['churned_customers']):,}", f"{r['churn_rate_pct']:.1f}%", f"${r['avg_spend']:,.0f}"]
    for ci, (xp, v) in enumerate(zip(s2_xs, vals)):
        col = ('#DC2626' if r['churn_rate_pct'] > 50 else '#16A34A') if ci == 3 else '#1E293B'
        ax.text(xp, ry, v, color=col, fontsize=8, fontweight=('bold' if ci == 3 else 'normal'), va='center', transform=ax.transAxes, zorder=4)

ax.add_patch(patches.Rectangle((0.03, 0.198), 0.43, 0.032, facecolor='#2B547E', transform=ax.transAxes, zorder=3))
s2b_cols = ["Discount Sensitivity Tier", "Customers", "Churned", "Churn %", "Avg Spend"]
for x_pos, cname in zip(s2_xs, s2b_cols):
    ax.text(x_pos, 0.214, cname, color='white', fontsize=8, fontweight='bold', va='center', transform=ax.transAxes, zorder=4)

for idx, r in df_disc.iterrows():
    ry = 0.172 - idx * 0.027
    ax.add_patch(patches.Rectangle((0.03, ry - 0.012), 0.43, 0.026, facecolor='#F8FAFC' if idx % 2 else '#FFFFFF', edgecolor='#E2E8F0', lw=0.4, transform=ax.transAxes, zorder=2))
    vals = [r['discount_tier'], f"{int(r['total_customers']):,}", f"{int(r['churned_customers']):,}", f"{r['churn_rate_pct']:.1f}%", f"${r['avg_spend']:,.0f}"]
    for ci, (xp, v) in enumerate(zip(s2_xs, vals)):
        col = ('#DC2626' if r['churn_rate_pct'] > 40 else '#16A34A') if ci == 3 else '#1E293B'
        ax.text(xp, ry, v, color=col, fontsize=8, fontweight=('bold' if ci == 3 else 'normal'), va='center', transform=ax.transAxes, zorder=4)

# Bottom Right: Sheet 3 RFM Strategy
draw_rounded_box(ax, 0.485, 0.065, 0.495, 0.37, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.1, radius=0.006)
ax.text(0.498, 0.415, "SHEET 3: RFM CUSTOMER SEGMENTS & RETENTION PLAYBOOK", fontsize=10.5, fontweight='bold', color='#1B365D', va='center', transform=ax.transAxes, zorder=3)

ax.add_patch(patches.Rectangle((0.495, 0.365), 0.475, 0.032, facecolor='#1B365D', transform=ax.transAxes, zorder=3))
s3_cols = ["RFM Segment", "Customers", "Churn %", "Total Spend", "Avg CLV"]
s3_xs = [0.502, 0.690, 0.765, 0.835, 0.915]
for x_pos, cname in zip(s3_xs, s3_cols):
    ax.text(x_pos, 0.381, cname, color='white', fontsize=8, fontweight='bold', va='center', transform=ax.transAxes, zorder=4)

for idx, r in rfm_grp.head(8).iterrows():
    ry = 0.335 - idx * 0.034
    ax.add_patch(patches.Rectangle((0.495, ry - 0.014), 0.475, 0.032, facecolor='#F8FAFC' if idx % 2 else '#FFFFFF', edgecolor='#E2E8F0', lw=0.4, transform=ax.transAxes, zorder=2))
    vals = [
        r['rfm_segment'][:28],
        f"{int(r['customer_cnt']):,}",
        f"{r['churn_rate']*100:.1f}%",
        f"${r['total_spend']:,.0f}",
        f"${r['avg_clv']:,.0f}"
    ]
    for ci, (xp, v) in enumerate(zip(s3_xs, vals)):
        ax.text(xp, ry, v, color='#1E293B', fontsize=8, fontweight=('bold' if ci == 0 else 'normal'), va='center', transform=ax.transAxes, zorder=4)

# Bottom Excel Sheet Tabs Bar
ax.add_patch(patches.Rectangle((0, 0), 1, 0.045, facecolor='#E2E8F0', transform=ax.transAxes, zorder=1))
tabs = [("Executive Overview", True, 0.03, 0.145), ("Churn & Retention Drivers", False, 0.185, 0.175), ("RFM Retention Strategy", False, 0.370, 0.165)]
for tname, active, tx, tw in tabs:
    fc = '#FFFFFF' if active else '#CBD5E1'
    tc = '#1B5E20' if active else '#334155'
    ax.add_patch(patches.Rectangle((tx, 0.006), tw, 0.034, facecolor=fc, edgecolor='#94A3B8', lw=0.8, transform=ax.transAxes, zorder=3))
    ax.text(tx + tw / 2, 0.023, tname, color=tc, fontsize=8.5, fontweight=('bold' if active else 'normal'), ha='center', va='center', transform=ax.transAxes, zorder=4)

plt.savefig('visualizations/09_excel_executive_dashboard_preview.png', dpi=220)
plt.close()


# =====================================================================
# IMAGE 10: POWER BI STAR SCHEMA & END-TO-END ARCHITECTURE
# =====================================================================
print("[*] Rendering 10_powerbi_star_schema_architecture.png...")
fig = plt.figure(figsize=(16, 9.5), dpi=220, facecolor='#F8FAFC')
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')

# Title
ax.add_patch(patches.Rectangle((0, 0.915), 1, 0.085, facecolor='#1B365D', transform=ax.transAxes, zorder=1))
ax.text(0.50, 0.968, "E-COMMERCE ANALYTICS ARCHITECTURE & POWER BI STAR SCHEMA", color='white',
        fontsize=15.5, fontweight='bold', ha='center', va='center', transform=ax.transAxes, zorder=3)
ax.text(0.50, 0.933, "End-to-End Data Pipeline: Synthetic Generation -> PostgreSQL/SQLite -> Python EDA -> Excel & Power BI Model",
        color='#CBD5E1', fontsize=10, ha='center', va='center', transform=ax.transAxes, zorder=3)

# Top Pipeline Band
ax.text(0.03, 0.880, "1. END-TO-END ANALYTICS PIPELINE", fontsize=11.5, fontweight='bold', color='#1B365D', transform=ax.transAxes)
stages = [
    ("1. Data Generation", "generate_dataset.py\n52,500 Orders\n10,000 Customers", "#DBEAFE", "#2563EB"),
    ("2. Relational Database", "PostgreSQL / SQLite\necommerce_sales.db\nIndexed Views", "#E0E7FF", "#4F46E5"),
    ("3. SQL Analytics", "6 SQL Scripts\nCTEs, LAG(), NTILE(5)\nCohorts & CLV", "#EDE9FE", "#7C3AED"),
    ("4. Python EDA & ML", "churn_driver_eda.py\nOdds Ratios\n11 High-Res Visuals", "#FCE7F3", "#DB2777"),
    ("5. BI Dashboards", "Excel Workbook (3 Tabs)\nPower BI Star Schema\n18 DAX Measures", "#DCFCE7", "#16A34A"),
]
st_w = 0.168
st_gap = 0.025
for i, (st_title, st_body, bg, ec) in enumerate(stages):
    sx = 0.03 + i * (st_w + st_gap)
    draw_rounded_box(ax, sx, 0.755, st_w, 0.11, facecolor=bg, edgecolor=ec, lw=1.6, radius=0.008)
    ax.text(sx + st_w / 2, 0.842, st_title, fontsize=9.5, fontweight='bold', color='#0F172A', ha='center', va='center', transform=ax.transAxes, zorder=3)
    ax.text(sx + st_w / 2, 0.793, st_body, fontsize=8.2, color='#334155', ha='center', va='center', transform=ax.transAxes, zorder=3)
    if i < len(stages) - 1:
        ax.annotate('', xy=(sx + st_w + st_gap - 0.004, 0.81), xytext=(sx + st_w + 0.004, 0.81),
                    xycoords='axes fraction', textcoords='axes fraction',
                    arrowprops=dict(arrowstyle='->', color='#475569', lw=2.0))

# Section 2: Star Schema ER Diagram
ax.text(0.03, 0.715, "2. POWER BI STAR SCHEMA DATA MODEL (data/processed/powerbi_star_schema/)",
        fontsize=11.5, fontweight='bold', color='#1B365D', transform=ax.transAxes)

def draw_table_card(x, y, w, h, title, header_color, rows):
    draw_rounded_box(ax, x, y, w, h, facecolor='#FFFFFF', edgecolor='#64748B', lw=1.4, radius=0.006)
    ax.add_patch(patches.Rectangle((x, y + h - 0.036), w, 0.036, facecolor=header_color, transform=ax.transAxes, zorder=3))
    ax.text(x + w / 2, y + h - 0.018, title, color='white', fontsize=9.5, fontweight='bold', ha='center', va='center', transform=ax.transAxes, zorder=4)
    line_y = y + h - 0.056
    step = (h - 0.048) / max(len(rows), 1)
    for r in rows:
        ax.text(x + 0.01, line_y, r, color='#1E293B', fontsize=8.0, family='monospace', va='center', transform=ax.transAxes, zorder=4)
        line_y -= step

# Center Fact Table
draw_table_card(0.36, 0.25, 0.28, 0.36, "FACT: fact_orders (52,500 rows)", "#1B365D", [
    "PK  order_id",
    "FK  customer_id  --> dim_customers",
    "FK  order_date   --> dim_date",
    "    order_status, payment_method",
    "    discount_tier, discount_pct",
    "    gross_subtotal, discount_amt",
    "    net_amount, order_cogs, profit",
    "    delivery_delay_days, is_delayed",
])

# dim_date (Top Left)
draw_table_card(0.04, 0.44, 0.23, 0.22, "DIM: dim_date", "#2B547E", [
    "PK  date (2023-11 to 2025-12)",
    "    year, quarter, month",
    "    month_name, year_month",
    "    day_of_week, is_weekend",
])

# dim_customers (Bottom Left)
draw_table_card(0.04, 0.13, 0.23, 0.26, "DIM: dim_customers (10,000)", "#2B547E", [
    "PK  customer_id",
    "FK  region --> dim_regions",
    "    customer_name, gender",
    "    acquisition_channel",
    "    order_count, total_spent",
    "    is_churned, rfm_segment",
])

# dim_regions (Bottom Center)
draw_table_card(0.38, 0.03, 0.24, 0.15, "DIM: dim_regions (5 Markets)", "#0F766E", [
    "PK  region (North/South/East...)",
    "    regional_manager",
    "    target_sales_2025",
])

# order_items (Top Right)
draw_table_card(0.73, 0.42, 0.24, 0.24, "BRIDGE: order_items (75,099)", "#4338CA", [
    "PK  order_item_id",
    "FK  order_id   --> fact_orders",
    "FK  product_id --> dim_products",
    "    quantity, unit_price",
    "    net_amount, item_cogs",
])

# dim_products (Bottom Right)
draw_table_card(0.73, 0.15, 0.24, 0.20, "DIM: dim_products (50 SKUs)", "#2B547E", [
    "PK  product_id",
    "    product_name",
    "    category (5 Categories)",
    "    base_unit_price, cogs",
])

# Connectors & Cardinality labels
def connect_boxes(x1, y1, x2, y2, label_1, label_2, lx, ly):
    ax.plot([x1, x2], [y1, y2], color='#475569', lw=1.8, linestyle='-', transform=ax.transAxes, zorder=1)
    ax.text(lx, ly, f"{label_1}  to  {label_2}", fontsize=7.8, fontweight='bold', color='#0F172A',
            bbox=dict(boxstyle='round,pad=0.2', facecolor='#FEF3C7', edgecolor='#D97706', lw=0.8),
            ha='center', va='center', transform=ax.transAxes, zorder=5)

connect_boxes(0.27, 0.54, 0.36, 0.50, "1", "*", 0.315, 0.545)      # dim_date -> fact_orders
connect_boxes(0.27, 0.30, 0.36, 0.36, "1", "*", 0.315, 0.355)      # dim_customers -> fact_orders
connect_boxes(0.27, 0.16, 0.38, 0.11, "*", "1", 0.325, 0.115)      # dim_customers -> dim_regions
connect_boxes(0.64, 0.52, 0.73, 0.54, "1", "*", 0.685, 0.555)      # fact_orders -> order_items
connect_boxes(0.85, 0.35, 0.85, 0.42, "1", "*", 0.888, 0.385)      # dim_products -> order_items

# DAX Summary Box (Bottom Right Corner / Info Banner)
draw_rounded_box(ax, 0.73, 0.03, 0.24, 0.095, facecolor='#ECFDF5', edgecolor='#16A34A', lw=1.2, radius=0.006)
ax.text(0.85, 0.098, "18 Production DAX Measures", fontsize=9, fontweight='bold', color='#166534', ha='center', va='center', transform=ax.transAxes, zorder=4)
ax.text(0.85, 0.060, "CLV, Churn %, MoM/YoY Growth,\n3-Mo Moving Avg, Variance %", fontsize=7.8, color='#14532D', ha='center', va='center', transform=ax.transAxes, zorder=4)

plt.savefig('visualizations/10_powerbi_star_schema_architecture.png', dpi=220)
plt.close()


# =====================================================================
# IMAGE 11: POWER BI EXECUTIVE DASHBOARD PREVIEW (16:9 CANVAS)
# =====================================================================
print("[*] Rendering 11_powerbi_executive_dashboard_mockup.png...")
fig = plt.figure(figsize=(16, 9.2), dpi=220, facecolor='#F1F5F9')

# Top Header Banner
ax_bg = fig.add_axes([0, 0, 1, 1])
ax_bg.set_xlim(0, 1)
ax_bg.set_ylim(0, 1)
ax_bg.axis('off')

ax_bg.add_patch(patches.Rectangle((0, 0.915), 1, 0.085, facecolor='#1B365D', transform=ax_bg.transAxes, zorder=1))
ax_bg.text(0.025, 0.964, "POWER BI EXECUTIVE DASHBOARD  |  E-COMMERCE SALES & CHURN ANALYTICS",
           color='white', fontsize=14, fontweight='bold', va='center', transform=ax_bg.transAxes, zorder=3)
ax_bg.text(0.025, 0.931, "Leadership & CRM Retention View  |  52,500 Orders  |  10,000 Customers  |  Star Schema Model",
           color='#BFDBFE', fontsize=9.5, va='center', transform=ax_bg.transAxes, zorder=3)

# Slicer pills on top right
slicers = [
    ("Years: 2024 - 2025", 0.625, 0.115),
    ("Regions: All (5)", 0.750, 0.105),
    ("Status: Valid Orders", 0.865, 0.115),
]
for s_txt, sx, sw in slicers:
    draw_rounded_box(ax_bg, sx, 0.933, sw, 0.045, facecolor='#2B547E', edgecolor='#60A5FA', lw=1.0, radius=0.006)
    ax_bg.text(sx + sw / 2, 0.955, s_txt, color='white', fontsize=8.0, fontweight='bold', ha='center', va='center', transform=ax_bg.transAxes, zorder=4)

# KPI Row (5 Power BI Cards)
pbi_kpis = [
    ("TOTAL NET REVENUE", f"${total_rev/1e6:.2f}M", f"{gross_margin:.1f}% Gross Margin", "#1B365D"),
    ("GROSS PROFIT", f"${total_profit/1e6:.2f}M", f"{total_orders_cnt:,} Valid Orders", "#0F766E"),
    ("ACTIVE CUSTOMERS", f"{active_customers_cnt:,}", f"Churn Rate: {overall_churn_rate:.2f}%", "#DC2626"),
    ("HISTORICAL CLV", f"${overall_clv_rev:.2f}", "Avg Spend / Customer", "#2563EB"),
    ("AVG ORDER VALUE", f"${avg_order_val:.2f}", "24-Month Basket Avg", "#7C3AED"),
]
kw = 0.180
kgap = 0.015
for i, (kt, kv, ks, accent) in enumerate(pbi_kpis):
    kx = 0.02 + i * (kw + kgap)
    draw_rounded_box(ax_bg, kx, 0.785, kw, 0.11, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.0, radius=0.008)
    ax_bg.add_patch(patches.Rectangle((kx, 0.888), kw, 0.007, facecolor=accent, transform=ax_bg.transAxes, zorder=3))
    ax_bg.text(kx + 0.012, 0.865, kt, fontsize=8.5, fontweight='bold', color='#64748B', va='center', transform=ax_bg.transAxes, zorder=3)
    ax_bg.text(kx + 0.012, 0.828, kv, fontsize=17, fontweight='bold', color='#0F172A', va='center', transform=ax_bg.transAxes, zorder=3)
    ax_bg.text(kx + 0.012, 0.799, ks, fontsize=8.2, fontweight='bold', color=accent, va='center', transform=ax_bg.transAxes, zorder=3)

# Panel Containers
draw_rounded_box(ax_bg, 0.02, 0.41, 0.52, 0.355, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.0, radius=0.008)
draw_rounded_box(ax_bg, 0.56, 0.41, 0.42, 0.355, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.0, radius=0.008)
draw_rounded_box(ax_bg, 0.02, 0.03, 0.46, 0.355, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.0, radius=0.008)
draw_rounded_box(ax_bg, 0.50, 0.03, 0.48, 0.355, facecolor='#FFFFFF', edgecolor='#CBD5E1', lw=1.0, radius=0.008)

# Visual 1 (Top Left): Monthly Revenue & 3-Mo Moving Avg
ax1 = fig.add_axes([0.06, 0.46, 0.45, 0.26])
monthly = valid_orders.set_index('order_date_dt').resample('ME')['net_amount'].sum().reset_index()
monthly = monthly[(monthly['order_date_dt'] >= '2024-01-01') & (monthly['order_date_dt'] <= '2025-12-31')].copy()
monthly['ma3'] = monthly['net_amount'].rolling(3, min_periods=1).mean()
x_m = np.arange(len(monthly))
ax1.bar(x_m, monthly['net_amount'] / 1e3, color='#4A90E2', alpha=0.82, width=0.65, label='Net Revenue ($k)')
ax1.plot(x_m, monthly['ma3'] / 1e3, color='#DC2626', lw=2.2, marker='o', markersize=3.5, label='3-Mo Moving Avg')
ax1.set_title("Monthly Net Revenue & 3-Month Moving Average (2024 - 2025)", fontsize=10.5, fontweight='bold', color='#1B365D', loc='left', pad=8)
ax1.set_xticks(x_m[::3])
ax1.set_xticklabels(monthly['order_date_dt'].dt.strftime('%b %y').iloc[::3], fontsize=8)
ax1.set_ylabel("Revenue ($k)", fontsize=8.5, fontweight='bold')
ax1.grid(axis='y', linestyle='--', alpha=0.4)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.legend(loc='upper left', fontsize=8, frameon=False)

# Visual 2 (Top Right): Regional Actual vs Target
ax2 = fig.add_axes([0.62, 0.46, 0.34, 0.26])
y_r = np.arange(len(reg_merged))
ax2.barh(y_r + 0.18, reg_merged['target_sales_2025'] / 1e6, height=0.34, color='#CBD5E1', label='2025 Target')
ax2.barh(y_r - 0.18, reg_merged['actual_rev'] / 1e6, height=0.34, color='#1B365D', label='Actual Sales')
ax2.set_yticks(y_r)
ax2.set_yticklabels(reg_merged['region'], fontsize=8.5, fontweight='bold')
ax2.invert_yaxis()
ax2.set_title("Regional Revenue vs 2025 Target ($M)", fontsize=10.5, fontweight='bold', color='#1B365D', loc='left', pad=8)
ax2.set_xlabel("Revenue ($ Millions)", fontsize=8.5, fontweight='bold')
ax2.set_xlim(0, 3.1)
for i, r in reg_merged.iterrows():
    ax2.text(r['actual_rev'] / 1e6 + 0.05, i - 0.18, f"${r['actual_rev']/1e6:.2f}M ({r['variance_pct']:.1f}%)",
             va='center', fontsize=7.5, fontweight='bold', color='#B91C1C')
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)
ax2.legend(loc='lower right', fontsize=8, frameon=False)

# Visual 3 (Bottom Left): Revenue by Product Category
valid_ids = set(valid_orders['order_id'])
items_valid = df_items[df_items['order_id'].isin(valid_ids)].merge(df_products[['product_id', 'category']], on='product_id')
cat_rev = items_valid.groupby('category', as_index=False)['net_amount'].sum().sort_values('net_amount', ascending=True)

ax3 = fig.add_axes([0.145, 0.08, 0.31, 0.26])
cat_colors = ['#60A5FA', '#3B82F6', '#2563EB', '#1D4ED8', '#1B365D']
bars3 = ax3.barh(cat_rev['category'], cat_rev['net_amount'] / 1e6, color=cat_colors[:len(cat_rev)], height=0.58)
ax3.set_title("Net Revenue by Product Category ($M)", fontsize=10.5, fontweight='bold', color='#1B365D', loc='left', pad=8)
ax3.set_xlabel("Net Item Revenue ($ Millions)", fontsize=8.5, fontweight='bold')
ax3.set_xlim(0, (cat_rev['net_amount'].max() / 1e6) * 1.28)
for b in bars3:
    w = b.get_width()
    ax3.text(w + 0.03, b.get_y() + b.get_height() / 2, f"${w:.2f}M", va='center', fontsize=8.2, fontweight='bold', color='#0F172A')
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

# Visual 4 (Bottom Right): Churn Rate by Order Frequency
ax4 = fig.add_axes([0.56, 0.08, 0.39, 0.26])
bars4 = ax4.bar(df_freq['freq_bucket'], df_freq['churn_rate_pct'], color=['#DC2626', '#F97316', '#3B82F6', '#16A34A'], width=0.52)
ax4.set_title("Churn Rate by Order Frequency (The 1-to-2 Order Chasm)", fontsize=10.5, fontweight='bold', color='#1B365D', loc='left', pad=8)
ax4.set_ylabel("Churn Rate (%)", fontsize=8.5, fontweight='bold')
ax4.set_ylim(0, 115)
for b in bars4:
    h = b.get_height()
    ax4.text(b.get_x() + b.get_width() / 2, h + 2.5, f"{h:.1f}%", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#0F172A')
ax4.spines['top'].set_visible(False)
ax4.spines['right'].set_visible(False)

plt.savefig('visualizations/11_powerbi_executive_dashboard_mockup.png', dpi=220)
plt.close()

print("[+] Successfully generated 09, 10, and 11 dashboard & architecture images in visualizations/!")

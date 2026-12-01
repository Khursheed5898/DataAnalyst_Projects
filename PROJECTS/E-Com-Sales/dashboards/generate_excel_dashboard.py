"""
Executive Excel Dashboard Generator
Generates a polished multi-tab Excel workbook:
Ecommerce_Executive_Dashboard.xlsx
Includes KPI cards, regional sales variance, churn drivers, RFM segmentation,
and formatted data tables with professional styling.
"""

import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import pandas as pd

print("[*] Starting Excel Dashboard Generation...")

# Load source data
df_orders = pd.read_csv('data/raw/orders.csv')
df_customers = pd.read_csv('data/raw/customers.csv')
df_regions = pd.read_csv('data/processed/powerbi_star_schema/dim_regions.csv')
df_freq = pd.read_csv('reports/churn_by_order_frequency.csv')
df_disc = pd.read_csv('reports/churn_by_discount_tier.csv')
df_delay = pd.read_csv('reports/churn_by_delivery_delays.csv')

# Precalculate KPIs
valid_orders = df_orders[df_orders['order_status'] != 'Cancelled']
total_rev = valid_orders['net_amount'].sum()
total_profit = valid_orders['profit'].sum()
total_orders_cnt = len(valid_orders)
avg_order_val = valid_orders['net_amount'].mean()
total_customers_cnt = len(df_customers)
overall_churn_rate = df_customers['is_churned'].mean()
overall_clv_rev = df_customers['total_spent'].mean()
overall_clv_profit = (df_customers['total_spent'] * 0.45).mean()

# Create Workbook
wb = openpyxl.Workbook()
wb.remove(wb.active) # Remove default sheet

# Color Palette & Styles
navy_dark = "1B365D"
navy_light = "2B547E"
accent_blue = "4A90E2"
kpi_bg = "F0F4F8"
border_color = "CBD5E1"
gray_light = "F8FAFC"

title_font = Font(name="Calibri", size=16, bold=True, color="FFFFFF")
subtitle_font = Font(name="Calibri", size=11, italic=True, color="FFFFFF")
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
bold_font = Font(name="Calibri", size=11, bold=True, color="000000")
regular_font = Font(name="Calibri", size=11, color="333333")
kpi_label_font = Font(name="Calibri", size=9, bold=True, color="555555")
kpi_val_font = Font(name="Calibri", size=18, bold=True, color="1B365D")

thin_border = Border(
    left=Side(style='thin', color=border_color),
    right=Side(style='thin', color=border_color),
    top=Side(style='thin', color=border_color),
    bottom=Side(style='thin', color=border_color)
)

double_bottom = Border(
    left=Side(style='thin', color=border_color),
    right=Side(style='thin', color=border_color),
    top=Side(style='thin', color=border_color),
    bottom=Side(style='double', color="1B365D")
)

# =====================================================================
# SHEET 1: EXECUTIVE OVERVIEW
# =====================================================================
print("[*] Building Sheet 1: Executive Overview...")
ws1 = wb.create_sheet(title="Executive Overview")
ws1.views.sheetView[0].showGridLines = True

# Title Header Banner
ws1.merge_cells("B2:J2")
ws1["B2"] = "E-COMMERCE EXECUTIVE SALES & CUSTOMER RETENTION DASHBOARD"
ws1["B2"].font = title_font
ws1["B2"].fill = PatternFill(start_color=navy_dark, end_color=navy_dark, fill_type="solid")
ws1["B2"].alignment = Alignment(horizontal="center", vertical="center")
ws1.row_dimensions[2].height = 35

ws1.merge_cells("B3:J3")
ws1["B3"] = "Executive Metrics, CLV Tracking, Regional Performance & Churn Prevention Insights"
ws1["B3"].font = subtitle_font
ws1["B3"].fill = PatternFill(start_color=navy_light, end_color=navy_light, fill_type="solid")
ws1["B3"].alignment = Alignment(horizontal="center", vertical="center")
ws1.row_dimensions[3].height = 20

# KPI Cards row 5 & 6
kpis = [
    ("TOTAL NET REVENUE", f"${total_rev:,.0f}", "B", "C"),
    ("GROSS PROFIT", f"${total_profit:,.0f}", "D", "E"),
    ("TOTAL ORDERS", f"{total_orders_cnt:,}", "F", "F"),
    ("AVG ORDER VALUE", f"${avg_order_val:.2f}", "G", "G"),
    ("CHURN RATE", f"{overall_churn_rate*100:.1f}%", "H", "H"),
    ("AVG CLV (SPEND)", f"${overall_clv_rev:,.0f}", "I", "J")
]

ws1.row_dimensions[5].height = 18
ws1.row_dimensions[6].height = 32

for title, val, start_col, end_col in kpis:
    if start_col != end_col:
        ws1.merge_cells(f"{start_col}5:{end_col}5")
        ws1.merge_cells(f"{start_col}6:{end_col}6")
    ws1[f"{start_col}5"] = title
    ws1[f"{start_col}5"].font = kpi_label_font
    ws1[f"{start_col}5"].fill = PatternFill(start_color=kpi_bg, end_color=kpi_bg, fill_type="solid")
    ws1[f"{start_col}5"].alignment = Alignment(horizontal="center", vertical="center")
    
    ws1[f"{start_col}6"] = val
    ws1[f"{start_col}6"].font = kpi_val_font
    ws1[f"{start_col}6"].fill = PatternFill(start_color=kpi_bg, end_color=kpi_bg, fill_type="solid")
    ws1[f"{start_col}6"].alignment = Alignment(horizontal="center", vertical="center")
    
    # Border
    for col_letter in [start_col, end_col]:
        ws1[f"{col_letter}5"].border = thin_border
        ws1[f"{col_letter}6"].border = thin_border

# Section: Regional Sales Variance Table (Row 9)
ws1.cell(row=9, column=2, value="REGIONAL SALES VARIANCE & BENCHMARK PERFORMANCE (2025)").font = Font(name="Calibri", size=13, bold=True, color=navy_dark)

reg_headers = ["Region", "Regional Manager", "2025 Target Sales", "Actual Revenue", "Variance ($)", "Variance (%)", "Customer Count", "Churn Rate (%)", "Avg CLV ($)"]
for col_idx, h in enumerate(reg_headers, start=2):
    cell = ws1.cell(row=11, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = PatternFill(start_color=navy_dark, end_color=navy_dark, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
ws1.row_dimensions[11].height = 25

# Calculate regional metrics
reg_actuals = valid_orders.merge(df_customers[['customer_id', 'region']], on='customer_id')
reg_grp = reg_actuals.groupby('region').agg(
    actual_rev=('net_amount', 'sum'),
    cust_cnt=('customer_id', 'nunique')
).reset_index()

reg_merged = df_regions.merge(reg_grp, on='region', how='left')
reg_merged['variance_dollars'] = reg_merged['actual_rev'] - reg_merged['target_sales_2025']
reg_merged['variance_pct'] = (reg_merged['variance_dollars'] / reg_merged['target_sales_2025']) * 100

# Churn & CLV by region
reg_cust = df_customers.groupby('region').agg(
    churn_rate=('is_churned', 'mean'),
    avg_clv=('total_spent', 'mean')
).reset_index()
reg_merged = reg_merged.merge(reg_cust, on='region', how='left')

for r_idx, row in reg_merged.iterrows():
    row_num = 12 + r_idx
    ws1.cell(row=row_num, column=2, value=row['region']).alignment = Alignment(horizontal="left")
    ws1.cell(row=row_num, column=3, value=row['regional_manager']).alignment = Alignment(horizontal="left")
    
    c_tgt = ws1.cell(row=row_num, column=4, value=row['target_sales_2025'])
    c_tgt.number_format = "$#,##0"
    
    c_act = ws1.cell(row=row_num, column=5, value=row['actual_rev'])
    c_act.number_format = "$#,##0"
    
    c_var = ws1.cell(row=row_num, column=6, value=row['variance_dollars'])
    c_var.number_format = "$#,##0"
    c_var.font = Font(name="Calibri", size=11, bold=True, color="008000" if row['variance_dollars'] >= 0 else "CC0000")
    
    c_var_pct = ws1.cell(row=row_num, column=7, value=row['variance_pct']/100.0)
    c_var_pct.number_format = "0.0%"
    c_var_pct.font = Font(name="Calibri", size=11, bold=True, color="008000" if row['variance_pct'] >= 0 else "CC0000")
    
    c_cnt = ws1.cell(row=row_num, column=8, value=row['cust_cnt'])
    c_cnt.number_format = "#,##0"
    
    c_churn = ws1.cell(row=row_num, column=9, value=row['churn_rate'])
    c_churn.number_format = "0.0%"
    
    c_clv = ws1.cell(row=row_num, column=10, value=row['avg_clv'])
    c_clv.number_format = "$#,##0"
    
    for c in range(2, 11):
        ws1.cell(row=row_num, column=c).border = thin_border

# Summary Total Row
tot_row = 12 + len(reg_merged)
ws1.cell(row=tot_row, column=2, value="Total / Benchmark Average").font = bold_font
ws1.cell(row=tot_row, column=4, value=f"=SUM(D12:D{tot_row-1})").number_format = "$#,##0"
ws1.cell(row=tot_row, column=5, value=f"=SUM(E12:E{tot_row-1})").number_format = "$#,##0"
ws1.cell(row=tot_row, column=6, value=f"=SUM(F12:F{tot_row-1})").number_format = "$#,##0"
ws1.cell(row=tot_row, column=7, value=f"=(E{tot_row}-D{tot_row})/D{tot_row}").number_format = "0.0%"
ws1.cell(row=tot_row, column=8, value=f"=SUM(H12:H{tot_row-1})").number_format = "#,##0"
ws1.cell(row=tot_row, column=9, value=f"=AVERAGE(I12:I{tot_row-1})").number_format = "0.0%"
ws1.cell(row=tot_row, column=10, value=f"=AVERAGE(J12:J{tot_row-1})").number_format = "$#,##0"

for c in range(2, 11):
    ws1.cell(row=tot_row, column=c).border = double_bottom
    ws1.cell(row=tot_row, column=c).font = bold_font

# Section: Monthly Revenue & Seasonality Summary (Row 19)
ws1.cell(row=19, column=2, value="MONTHLY REVENUE & PROFIT SEASONALITY TRENDS (2024 - 2025)").font = Font(name="Calibri", size=13, bold=True, color=navy_dark)

valid_orders['order_date_dt'] = pd.to_datetime(valid_orders['order_date'])
monthly_agg = valid_orders.groupby(valid_orders['order_date_dt'].dt.strftime('%Y-%m')).agg(
    orders=('order_id', 'count'),
    revenue=('net_amount', 'sum'),
    profit=('profit', 'sum')
).reset_index().rename(columns={'order_date_dt': 'year_month'})

m_headers = ["Month", "Total Orders", "Net Revenue", "Gross Profit", "Profit Margin (%)"]
for col_idx, h in enumerate(m_headers, start=2):
    cell = ws1.cell(row=21, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = PatternFill(start_color=navy_dark, end_color=navy_dark, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
ws1.row_dimensions[21].height = 25

for m_idx, row in monthly_agg.iterrows():
    row_num = 22 + m_idx
    ws1.cell(row=row_num, column=2, value=row['year_month']).alignment = Alignment(horizontal="center")
    
    c_ord = ws1.cell(row=row_num, column=3, value=row['orders'])
    c_ord.number_format = "#,##0"
    
    c_r = ws1.cell(row=row_num, column=4, value=row['revenue'])
    c_r.number_format = "$#,##0"
    
    c_p = ws1.cell(row=row_num, column=5, value=row['profit'])
    c_p.number_format = "$#,##0"
    
    margin = (row['profit'] / row['revenue']) if row['revenue'] > 0 else 0
    c_m = ws1.cell(row=row_num, column=6, value=margin)
    c_m.number_format = "0.0%"
    
    for c in range(2, 7):
        ws1.cell(row=row_num, column=c).border = thin_border

# =====================================================================
# SHEET 2: CHURN & RETENTION DRIVERS
# =====================================================================
print("[*] Building Sheet 2: Churn & Retention Drivers...")
ws2 = wb.create_sheet(title="Churn & Retention Drivers")
ws2.views.sheetView[0].showGridLines = True

ws2.merge_cells("B2:H2")
ws2["B2"] = "ROOT CAUSE CHURN DRIVER ANALYSIS"
ws2["B2"].font = title_font
ws2["B2"].fill = PatternFill(start_color=navy_dark, end_color=navy_dark, fill_type="solid")
ws2["B2"].alignment = Alignment(horizontal="center", vertical="center")
ws2.row_dimensions[2].height = 32

# Table 1: Churn by Order Frequency
ws2.cell(row=4, column=2, value="1. Churn Rate by Customer Order Frequency").font = Font(name="Calibri", size=12, bold=True, color=navy_dark)
t1_headers = ["Order Frequency Bucket", "Total Customers", "Churned Customers", "Churn Rate (%)", "Avg Spend ($)"]
for col_idx, h in enumerate(t1_headers, start=2):
    cell = ws2.cell(row=5, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = PatternFill(start_color=navy_light, end_color=navy_light, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for idx, r in df_freq.iterrows():
    row_num = 6 + idx
    ws2.cell(row=row_num, column=2, value=r['freq_bucket']).alignment = Alignment(horizontal="left")
    ws2.cell(row=row_num, column=3, value=r['total_customers']).number_format = "#,##0"
    ws2.cell(row=row_num, column=4, value=r['churned_customers']).number_format = "#,##0"
    c_rate = ws2.cell(row=row_num, column=5, value=r['churn_rate_pct']/100.0)
    c_rate.number_format = "0.0%"
    c_rate.font = Font(name="Calibri", size=11, bold=True, color="CC0000" if r['churn_rate_pct'] > 50 else "008000")
    ws2.cell(row=row_num, column=6, value=r['avg_spend']).number_format = "$#,##0"
    for c in range(2, 7):
        ws2.cell(row=row_num, column=c).border = thin_border

# Table 2: Churn by Discount Tier
start_r2 = 12
ws2.cell(row=start_r2, column=2, value="2. Churn Rate by Discount Sensitivity Tier").font = Font(name="Calibri", size=12, bold=True, color=navy_dark)
t2_headers = ["Discount Tier", "Total Customers", "Churned Customers", "Churn Rate (%)", "Avg Spend ($)"]
for col_idx, h in enumerate(t2_headers, start=2):
    cell = ws2.cell(row=start_r2+1, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = PatternFill(start_color=navy_light, end_color=navy_light, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for idx, r in df_disc.iterrows():
    row_num = start_r2 + 2 + idx
    ws2.cell(row=row_num, column=2, value=r['discount_tier']).alignment = Alignment(horizontal="left")
    ws2.cell(row=row_num, column=3, value=r['total_customers']).number_format = "#,##0"
    ws2.cell(row=row_num, column=4, value=r['churned_customers']).number_format = "#,##0"
    c_rate = ws2.cell(row=row_num, column=5, value=r['churn_rate_pct']/100.0)
    c_rate.number_format = "0.0%"
    c_rate.font = Font(name="Calibri", size=11, bold=True, color="CC0000" if r['churn_rate_pct'] > 40 else "008000")
    ws2.cell(row=row_num, column=6, value=r['avg_spend']).number_format = "$#,##0"
    for c in range(2, 7):
        ws2.cell(row=row_num, column=c).border = thin_border

# Table 3: Churn by Delivery Delays
start_r3 = 20
ws2.cell(row=start_r3, column=2, value="3. Churn Rate by Delivery Delay Experience").font = Font(name="Calibri", size=12, bold=True, color=navy_dark)
t3_headers = ["Delivery Delay Bucket", "Total Customers", "Churned Customers", "Churn Rate (%)", "Avg Delay Days"]
for col_idx, h in enumerate(t3_headers, start=2):
    cell = ws2.cell(row=start_r3+1, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = PatternFill(start_color=navy_light, end_color=navy_light, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")

for idx, r in df_delay.iterrows():
    row_num = start_r3 + 2 + idx
    ws2.cell(row=row_num, column=2, value=r['delay_bucket']).alignment = Alignment(horizontal="left")
    ws2.cell(row=row_num, column=3, value=r['total_customers']).number_format = "#,##0"
    ws2.cell(row=row_num, column=4, value=r['churned_customers']).number_format = "#,##0"
    c_rate = ws2.cell(row=row_num, column=5, value=r['churn_rate_pct']/100.0)
    c_rate.number_format = "0.0%"
    c_rate.font = Font(name="Calibri", size=11, bold=True)
    ws2.cell(row=row_num, column=6, value=r['avg_delay_days']).number_format = "0.0"
    for c in range(2, 7):
        ws2.cell(row=row_num, column=c).border = thin_border

# =====================================================================
# SHEET 3: RFM CUSTOMER SEGMENTS & RETENTION CAMPAIGNS
# =====================================================================
print("[*] Building Sheet 3: RFM Customer Segments...")
ws3 = wb.create_sheet(title="RFM Retention Strategy")
ws3.views.sheetView[0].showGridLines = True

ws3.merge_cells("B2:I2")
ws3["B2"] = "TARGETED RETENTION CAMPAIGNS BY RFM SEGMENT"
ws3["B2"].font = title_font
ws3["B2"].fill = PatternFill(start_color=navy_dark, end_color=navy_dark, fill_type="solid")
ws3["B2"].alignment = Alignment(horizontal="center", vertical="center")
ws3.row_dimensions[2].height = 32

rfm_grp = df_customers.groupby('rfm_segment').agg(
    customer_cnt=('customer_id', 'count'),
    churned_cnt=('is_churned', 'sum'),
    churn_rate=('is_churned', 'mean'),
    avg_recency=('days_since_last_purchase', 'mean'),
    avg_orders=('order_count', 'mean'),
    total_spend=('total_spent', 'sum'),
    avg_clv=('total_spent', 'mean')
).reset_index().sort_values(by='total_spend', ascending=False)

rfm_strategies = {
    'Champions / Best Customers': "VIP loyalty rewards, early product access, referral advocacy incentives",
    'Loyal Customers': "Cross-sell premium categories, loyalty tier bonuses, personalized recommendations",
    'Potential Loyalists': "Membership onboarding program, targeted 2nd/3rd purchase bundle discounts",
    'Recent / New Customers': "Educational welcome email series, proactive support, satisfaction survey",
    'Needs Attention': "Limited-time reactivation coupons, feedback outreach, re-engagement emails",
    'At Risk / High-Value Lapsed': "Urgent VIP win-back telephone/direct mail outreach, personalized high-value incentive",
    'Lost / Churned Low-Value': "Low-cost seasonal automated clearance email reactivation campaigns",
    'Inactive / Never Purchased': "Welcome conversion discount, survey on onboarding friction"
}

rfm_headers = ["RFM Segment", "Customer Count", "Churn Rate (%)", "Avg Recency (Days)", "Avg Order Freq", "Total Revenue ($)", "Avg CLV ($)", "Recommended Retention Action"]
for col_idx, h in enumerate(rfm_headers, start=2):
    cell = ws3.cell(row=4, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = PatternFill(start_color=navy_dark, end_color=navy_dark, fill_type="solid")
    cell.alignment = Alignment(horizontal="center", vertical="center")
ws3.row_dimensions[4].height = 25

for idx, r in rfm_grp.iterrows():
    row_num = 5 + idx
    ws3.cell(row=row_num, column=2, value=r['rfm_segment']).alignment = Alignment(horizontal="left")
    ws3.cell(row=row_num, column=3, value=r['customer_cnt']).number_format = "#,##0"
    c_ch = ws3.cell(row=row_num, column=4, value=r['churn_rate'])
    c_ch.number_format = "0.0%"
    ws3.cell(row=row_num, column=5, value=r['avg_recency']).number_format = "0.0"
    ws3.cell(row=row_num, column=6, value=r['avg_orders']).number_format = "0.0"
    ws3.cell(row=row_num, column=7, value=r['total_spend']).number_format = "$#,##0"
    ws3.cell(row=row_num, column=8, value=r['avg_clv']).number_format = "$#,##0"
    strat = rfm_strategies.get(r['rfm_segment'], "Standard retention nurturing")
    ws3.cell(row=row_num, column=9, value=strat).alignment = Alignment(horizontal="left")
    
    for c in range(2, 10):
        ws3.cell(row=row_num, column=c).border = thin_border

# Auto-fit column widths across all sheets
for ws in [ws1, ws2, ws3]:
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            # Skip title merged banner row 2
            if cell.row in [2, 3]:
                continue
            if cell.value:
                val_str = str(cell.value)
                max_len = max(max_len, len(val_str))
        ws.column_dimensions[col_letter].width = max(max_len + 3, 12)

# Save Workbook
output_path = 'dashboards/Ecommerce_Executive_Dashboard.xlsx'
wb.save(output_path)
print(f"[+] Executive Excel Dashboard successfully created at: {output_path}!")

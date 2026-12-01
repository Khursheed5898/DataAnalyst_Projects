"""
Generate Publication-Quality Visualizations
Creates all charts matching resume bullets and executive presentation needs:
1. Seasonal revenue trends (with 3-month moving average)
2. Customer retention cohort heatmap
3. Churn rate vs Order Frequency
4. Churn rate vs Discount Tiers
5. Churn rate vs Delivery Delays
6. RFM Customer Segmentation Distribution
7. Churn Driver Feature Importance Ranking
"""

import os
import sys

# Configure writable cache before matplotlib import
os.environ['MPLCONFIGDIR'] = os.path.abspath('data/.mpl')
os.makedirs(os.environ['MPLCONFIGDIR'], exist_ok=True)

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg') # Headless non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16
})

os.makedirs('visualizations', exist_ok=True)
print("[*] Loading data for visualization...")

df_orders = pd.read_csv('data/raw/orders.csv')
df_customers = pd.read_csv('data/raw/customers.csv')

# -------------------------------------------------------------
# Chart 1: Seasonal Revenue Trends with 3-Month Moving Average
# -------------------------------------------------------------
print("[*] Creating Chart 1: Seasonal Revenue Trends...")
df_orders['order_date'] = pd.to_datetime(df_orders['order_date'])
df_valid_orders = df_orders[df_orders['order_status'] != 'Cancelled'].copy()

monthly = df_valid_orders.set_index('order_date').resample('ME').agg(
    total_revenue=('net_amount', 'sum'),
    order_count=('order_id', 'count')
).reset_index()

# Filter full months (Jan 2024 to Dec 2025)
monthly = monthly[(monthly['order_date'] >= '2024-01-01') & (monthly['order_date'] <= '2025-12-31')].copy()
monthly['revenue_3mo_avg'] = monthly['total_revenue'].rolling(window=3, min_periods=1).mean()
monthly['month_label'] = monthly['order_date'].dt.strftime('%b %Y')

fig, ax1 = plt.subplots(figsize=(14, 6))

color1 = '#1f77b4'
bars = ax1.bar(range(len(monthly)), monthly['total_revenue'] / 1e3, color=color1, alpha=0.75, width=0.6, label='Monthly Revenue ($k)')
ax1.set_ylabel('Total Revenue ($k)', color=color1, fontweight='bold')
ax1.tick_params(axis='y', labelcolor=color1)
ax1.set_xticks(range(len(monthly)))
ax1.set_xticklabels(monthly['month_label'], rotation=45, ha='right')

# Add 3-Month Moving Average Line
ax2 = ax1.twinx()
ax2.plot(range(len(monthly)), monthly['revenue_3mo_avg'] / 1e3, color='#d62728', linewidth=2.5, marker='o', label='3-Mo Moving Avg ($k)')
ax2.set_ylabel('3-Month Moving Average ($k)', color='#d62728', fontweight='bold')
ax2.tick_params(axis='y', labelcolor='#d62728')
ax2.grid(False)

# Annotate Q4 surges
nov_24_idx = monthly[monthly['month_label'] == 'Nov 2024'].index[0] - monthly.index[0]
dec_24_idx = monthly[monthly['month_label'] == 'Dec 2024'].index[0] - monthly.index[0]
nov_25_idx = monthly[monthly['month_label'] == 'Nov 2025'].index[0] - monthly.index[0]
dec_25_idx = monthly[monthly['month_label'] == 'Dec 2025'].index[0] - monthly.index[0]

max_rev_k = (monthly['total_revenue'] / 1e3).max()
ax1.set_ylim(0, max_rev_k * 1.18)
ax2.set_ylim(0, (monthly['revenue_3mo_avg'] / 1e3).max() * 1.18)

ax1.annotate('Q4 Holiday Peak (2024)', xy=(nov_24_idx+0.5, monthly.iloc[dec_24_idx]['total_revenue']/1e3),
             xytext=(nov_24_idx-2.2, (monthly.iloc[dec_24_idx]['total_revenue']/1e3) + 45),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5, headwidth=8),
             fontweight='bold', color='#333333')

ax1.annotate('Q4 Holiday Peak (2025)', xy=(nov_25_idx+0.5, monthly.iloc[dec_25_idx]['total_revenue']/1e3),
             xytext=(nov_25_idx-4.5, (monthly.iloc[dec_25_idx]['total_revenue']/1e3) + 48),
             arrowprops=dict(facecolor='black', shrink=0.05, width=1.5, headwidth=8),
             fontweight='bold', color='#333333')

plt.title('E-Commerce Seasonal Revenue Trends (2024 - 2025)\nUncovering Q4 Holiday Peaks and Mid-Year Cycles', fontsize=14, fontweight='bold', pad=15)
fig.tight_layout()
plt.savefig('visualizations/01_seasonal_revenue_trends.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 2: Customer Retention Cohort Heatmap
# -------------------------------------------------------------
print("[*] Creating Chart 2: Customer Retention Cohort Heatmap...")
cust_first = df_valid_orders.groupby('customer_id')['order_date'].min().reset_index()
cust_first.columns = ['customer_id', 'first_order_date']
cust_first['cohort_month'] = cust_first['first_order_date'].dt.to_period('M')

df_orders_cohort = df_valid_orders.merge(cust_first[['customer_id', 'cohort_month']], on='customer_id')
df_orders_cohort['order_month'] = df_orders_cohort['order_date'].dt.to_period('M')

cohort_matrix = df_orders_cohort.groupby(['cohort_month', 'order_month'])['customer_id'].nunique().reset_index()
cohort_matrix['cohort_index'] = (cohort_matrix['order_month'].dt.year - cohort_matrix['cohort_month'].dt.year) * 12 + \
                                (cohort_matrix['order_month'].dt.month - cohort_matrix['cohort_month'].dt.month)

# Pivot to matrix
cohort_pivot = cohort_matrix.pivot(index='cohort_month', columns='cohort_index', values='customer_id')
cohort_size = cohort_pivot.iloc[:, 0]
retention_matrix = cohort_pivot.divide(cohort_size, axis=0) * 100

# Select 2024 cohorts for clean 12-month visualization
retention_2024 = retention_matrix.loc['2024-01':'2024-12', 0:12]

plt.figure(figsize=(14, 8))
sns.heatmap(retention_2024, annot=True, fmt='.1f', cmap='Blues', cbar_kws={'label': 'Retention Rate (%)'}, vmin=10, vmax=100)
plt.title('Customer Retention Cohorts (2024 Monthly Cohorts)\nTracking Percentage of Active Retained Customers Over 12 Months', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Months Since Inception (Month 0 to Month 12)', fontweight='bold')
plt.ylabel('Cohort Inception Month', fontweight='bold')
plt.tight_layout()
plt.savefig('visualizations/02_cohort_retention_heatmap.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 3: Churn Rate vs Order Frequency
# -------------------------------------------------------------
print("[*] Creating Chart 3: Churn vs Order Frequency...")
df_freq = pd.read_csv('reports/churn_by_order_frequency.csv')

plt.figure(figsize=(9, 5.5))
bars = plt.bar(df_freq['freq_bucket'], df_freq['churn_rate_pct'], color=['#e74c3c', '#e67e22', '#3498db', '#2ecc71'], width=0.55)
plt.title('Customer Churn Rate by Order Frequency\nOne-Time Buyers vs Repeat Purchasing Retention Curve', fontsize=13, fontweight='bold', pad=12)
plt.ylabel('Churn Rate (%)', fontweight='bold')
plt.xlabel('Customer Lifetime Order Count', fontweight='bold')
plt.ylim(0, 100)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 2, f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

plt.axhline(df_customers['is_churned'].mean()*100, color='gray', linestyle='--', label=f'Baseline Avg Churn ({df_customers["is_churned"].mean()*100:.1f}%)')
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('visualizations/03_churn_by_order_frequency.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 4: Churn Rate vs Discount Tiers
# -------------------------------------------------------------
print("[*] Creating Chart 4: Churn vs Discount Tiers...")
df_disc = pd.read_csv('reports/churn_by_discount_tier.csv')

plt.figure(figsize=(9.5, 5.5))
colors = ['#2b5c8f', '#4682b4', '#d97706', '#dc2626']
bars = plt.bar(df_disc['discount_tier'], df_disc['churn_rate_pct'], color=colors, width=0.55)
plt.title('Customer Churn Rate Across Discount Tiers\nHigh Discount Sensitivity Drives Post-Promotion Churn', fontsize=13, fontweight='bold', pad=12)
plt.ylabel('Churn Rate (%)', fontweight='bold')
plt.xlabel('Customer Discount Tier', fontweight='bold')
plt.ylim(0, 88)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 1.5, f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('visualizations/04_churn_by_discount_tier.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 5: Churn Rate vs Delivery Delays
# -------------------------------------------------------------
print("[*] Creating Chart 5: Churn vs Delivery Delays...")
df_delay = pd.read_csv('reports/churn_by_delivery_delays.csv')

plt.figure(figsize=(9.5, 5.5))
bars = plt.bar(df_delay['delay_bucket'], df_delay['churn_rate_pct'], color=['#22c55e', '#f59e0b', '#f97316', '#ef4444'], width=0.55)
plt.title('Impact of Delivery Delays on Customer Churn\nLogistical Friction Exponentially Amplifies Customer Attrition', fontsize=13, fontweight='bold', pad=12)
plt.ylabel('Churn Rate (%)', fontweight='bold')
plt.xlabel('Delayed Orders Experienced by Customer', fontweight='bold')
plt.ylim(0, 70)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 1.5, f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('visualizations/05_churn_by_delivery_delays.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 6: RFM Customer Segmentation
# -------------------------------------------------------------
print("[*] Creating Chart 6: RFM Customer Segmentation...")
rfm_counts = df_customers['rfm_segment'].value_counts().reset_index()
rfm_counts.columns = ['rfm_segment', 'count']

plt.figure(figsize=(10, 6))
palette = sns.color_palette("viridis", len(rfm_counts))
bars = plt.barh(rfm_counts['rfm_segment'], rfm_counts['count'], color=palette)
plt.title('Customer Distribution by RFM Value Segments\nFoundational Segmentation for Retention Campaigns', fontsize=13, fontweight='bold', pad=12)
plt.xlabel('Customer Count', fontweight='bold')
plt.ylabel('RFM Segment', fontweight='bold')

for bar in bars:
    w = bar.get_width()
    plt.text(w + 30, bar.get_y() + bar.get_height()/2., f'{int(w):,} ({w/len(df_customers)*100:.1f}%)', 
             ha='left', va='center', fontsize=10, fontweight='bold')

plt.xlim(0, max(rfm_counts['count']) * 1.25)
plt.tight_layout()
plt.savefig('visualizations/06_rfm_customer_segments.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 7: Churn Driver Feature Importance Ranking
# -------------------------------------------------------------
print("[*] Creating Chart 7: Churn Driver Feature Importance...")
df_fi = pd.read_csv('reports/churn_driver_feature_importances.csv')

plt.figure(figsize=(10.5, 5.5))
fi_sorted = df_fi.sort_values(by='RF_Importance', ascending=True)
bars = plt.barh(fi_sorted['Feature'], fi_sorted['RF_Importance'], color='#3b82f6', height=0.6)
plt.title('Key Churn Drivers: Relative Effect Importance\nIdentifying Top Root Causes of Customer Churn', fontsize=13, fontweight='bold', pad=12)
plt.xlabel('Relative Feature Importance (%)', fontweight='bold')
plt.xlim(0, max(fi_sorted['RF_Importance']) * 1.3)

for bar in bars:
    w = bar.get_width()
    plt.text(w + 0.8, bar.get_y() + bar.get_height()/2., f'{w:.1f}%', ha='left', va='center', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('visualizations/07_churn_drivers_feature_importance.png', dpi=300)
plt.close()

# -------------------------------------------------------------
# Chart 8: Regional Revenue vs 2025 Target Performance
# -------------------------------------------------------------
print("[*] Creating Chart 8: Regional Revenue vs 2025 Target...")
df_regions = pd.read_csv('data/processed/powerbi_star_schema/dim_regions.csv')
reg_sales = df_valid_orders.merge(df_customers[['customer_id', 'region']], on='customer_id') \
    .groupby('region', as_index=False)['net_amount'].sum().rename(columns={'net_amount': 'actual_revenue'})
reg_perf = df_regions.merge(reg_sales, on='region', how='left').sort_values('actual_revenue', ascending=False)
reg_perf['variance_pct'] = ((reg_perf['actual_revenue'] - reg_perf['target_sales_2025']) / reg_perf['target_sales_2025']) * 100

x = np.arange(len(reg_perf))
width = 0.36
fig, ax = plt.subplots(figsize=(11, 6))
rects1 = ax.bar(x - width/2, reg_perf['target_sales_2025'] / 1e6, width, label='2025 Target Sales ($M)', color='#94a3b8')
rects2 = ax.bar(x + width/2, reg_perf['actual_revenue'] / 1e6, width, label='Actual Net Revenue ($M)', color='#1b365d')

ax.set_title('Regional Revenue Performance vs 2025 Target Benchmarks\nActual Realized Revenue & Target Variance Across All 5 Markets', fontsize=13, fontweight='bold', pad=14)
ax.set_ylabel('Revenue ($ Millions)', fontweight='bold')
ax.set_xlabel('Geographic Region (with Regional Manager)', fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([f"{r['region']}\n({r['regional_manager']})" for _, r in reg_perf.iterrows()])
ax.set_ylim(0, (reg_perf['target_sales_2025'].max() / 1e6) * 1.18)
ax.legend(loc='upper right')

for rect in rects1:
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2., h + 0.04, f'${h:.2f}M', ha='center', va='bottom', fontsize=9.5, color='#475569', fontweight='bold')

for rect, (_, row) in zip(rects2, reg_perf.iterrows()):
    h = rect.get_height()
    ax.text(rect.get_x() + rect.get_width()/2., h + 0.04, f'${h:.2f}M\n({row["variance_pct"]:.1f}%)',
            ha='center', va='bottom', fontsize=9, color='#b91c1c', fontweight='bold')

fig.tight_layout()
plt.savefig('visualizations/08_regional_sales_vs_target.png', dpi=300)
plt.close()

print("[+] All 8 publication-quality visualization charts successfully generated in visualizations/!")

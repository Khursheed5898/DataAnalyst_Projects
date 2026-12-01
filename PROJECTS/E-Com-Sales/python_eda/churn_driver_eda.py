"""
Exploratory Data Analysis & Churn Driver Statistical Modeling
Analyzes churn drivers across:
1. Order frequency
2. Discount tiers
3. Delivery delays
Computes odds ratios via Logistic Regression and relative feature importance.
"""

import os
import pandas as pd
import numpy as np

print("[*] Starting Python Churn Driver EDA & Statistical Modeling...")

# Load datasets
df_customers = pd.read_csv('data/raw/customers.csv')

# Filter to customer cohort eligible for churn evaluation (acquired > 90 days ago)
df_eval = df_customers[df_customers['days_as_customer'] > 90].copy()
print(f"[+] Active evaluation customer cohort: {len(df_eval):,} customers")
print(f"[+] Overall Churn Rate in Cohort: {df_eval['is_churned'].mean()*100:.2f}%")

# 2. Driver 1: Order Frequency vs Churn
df_eval['freq_bucket'] = pd.cut(
    df_eval['order_count'], 
    bins=[-1, 1, 2, 5, 50], 
    labels=['1 Order', '2 Orders', '3-5 Orders', '6+ Orders']
)
freq_analysis = df_eval.groupby('freq_bucket', observed=False).agg(
    total_customers=('customer_id', 'count'),
    churned_customers=('is_churned', 'sum'),
    churn_rate=('is_churned', 'mean'),
    avg_spend=('total_spent', 'mean')
).reset_index()
freq_analysis['churn_rate_pct'] = (freq_analysis['churn_rate'] * 100).round(2)
print("\n--- CHURN RATE BY ORDER FREQUENCY ---")
print(freq_analysis[['freq_bucket', 'total_customers', 'churn_rate_pct', 'avg_spend']])

# 3. Driver 2: Discount Tier vs Churn
df_eval['discount_tier'] = pd.cut(
    df_eval['avg_discount_pct'],
    bins=[-0.01, 0.0, 0.10, 0.25, 1.0],
    labels=['No Discount (0%)', 'Low (1-10%)', 'Medium (11-25%)', 'High (>25%)']
)
discount_analysis = df_eval.groupby('discount_tier', observed=False).agg(
    total_customers=('customer_id', 'count'),
    churned_customers=('is_churned', 'sum'),
    churn_rate=('is_churned', 'mean'),
    avg_spend=('total_spent', 'mean')
).reset_index()
discount_analysis['churn_rate_pct'] = (discount_analysis['churn_rate'] * 100).round(2)
print("\n--- CHURN RATE BY DISCOUNT TIER ---")
print(discount_analysis[['discount_tier', 'total_customers', 'churn_rate_pct', 'avg_spend']])

# 4. Driver 3: Delivery Delays vs Churn
df_eval['delay_bucket'] = pd.cut(
    df_eval['total_delayed_orders'],
    bins=[-1, 0, 1, 2, 20],
    labels=['0 Delayed Orders', '1 Delayed Order', '2 Delayed Orders', '3+ Delayed Orders']
)
delay_analysis = df_eval.groupby('delay_bucket', observed=False).agg(
    total_customers=('customer_id', 'count'),
    churned_customers=('is_churned', 'sum'),
    churn_rate=('is_churned', 'mean'),
    avg_delay_days=('avg_delay_days', 'mean')
).reset_index()
delay_analysis['churn_rate_pct'] = (delay_analysis['churn_rate'] * 100).round(2)
print("\n--- CHURN RATE BY DELIVERY DELAY EXPERIENCE ---")
print(delay_analysis[['delay_bucket', 'total_customers', 'churn_rate_pct', 'avg_delay_days']])

# 5. Statistical Modeling: Pure NumPy Logistic Regression (Odds Ratios) & Feature Importances
print("\n[*] Training NumPy Logistic Regression & Feature Importance model...")

features = ['order_count', 'avg_discount_pct', 'total_delayed_orders', 'avg_delay_days', 'avg_order_value', 'total_spent']
X = df_eval[features].fillna(0).values
y = df_eval['is_churned'].values

# Standardize features
X_mean = np.mean(X, axis=0)
X_std = np.std(X, axis=0) + 1e-8
X_norm = (X - X_mean) / X_std

# Add bias term
X_b = np.c_[np.ones((X_norm.shape[0], 1)), X_norm]

# Gradient descent for logistic regression
weights = np.zeros(X_b.shape[1])
lr = 0.05
epochs = 500

for _ in range(epochs):
    z = np.clip(np.dot(X_b, weights), -25, 25)
    p = 1.0 / (1.0 + np.exp(-z))
    gradient = np.dot(X_b.T, (p - y)) / len(y)
    weights -= lr * gradient

feature_weights = weights[1:]
odds_ratios = np.exp(feature_weights)

abs_effects = np.abs(feature_weights)
rel_importance = (abs_effects / np.sum(abs_effects)) * 100

df_model = pd.DataFrame({
    'Feature': [
        'Order Frequency (Lifetime Orders)',
        'Average Discount Sensitivity (%)',
        'Total Delivery Delays Experienced',
        'Average Delay Turnaround Days',
        'Average Order Value ($)',
        'Total Spend / Monetary ($)'
    ],
    'Std_Coeff': np.round(feature_weights, 4),
    'Odds_Ratio': np.round(odds_ratios, 4),
    'RF_Importance': np.round(rel_importance, 2)
}).sort_values(by='RF_Importance', ascending=False)

print("\n--- STATISTICAL DRIVER ANALYSIS: STANDARDIZED COEFFICIENTS & ODDS RATIOS ---")
print(df_model.to_string(index=False))

# Export reports
os.makedirs('reports', exist_ok=True)
df_model.to_csv('reports/churn_driver_feature_importances.csv', index=False)
freq_analysis.to_csv('reports/churn_by_order_frequency.csv', index=False)
discount_analysis.to_csv('reports/churn_by_discount_tier.csv', index=False)
delay_analysis.to_csv('reports/churn_by_delivery_delays.csv', index=False)

print("\n[+] Churn statistical analysis completed and tables saved to reports/!")

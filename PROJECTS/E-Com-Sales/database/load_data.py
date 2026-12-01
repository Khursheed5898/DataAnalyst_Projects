"""
Database Ingestion Script
Loads CSV datasets into SQLite (ecommerce_sales.db) and creates views and indexes.
Also compatible with PostgreSQL.
"""

import sqlite3
import pandas as pd
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'ecommerce_sales.db')

print(f"[*] Initializing local SQLite database at: {DB_PATH}")
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Read CSV files
df_cust = pd.read_csv('data/raw/customers.csv')
df_prod = pd.read_csv('data/raw/products.csv')
df_orders = pd.read_csv('data/raw/orders.csv')
df_items = pd.read_csv('data/raw/order_items.csv')
df_regions = pd.read_csv('data/processed/powerbi_star_schema/dim_regions.csv')

# Write to SQLite
print("[*] Loading customers...")
df_cust.to_sql('customers', conn, if_exists='replace', index=False)

print("[*] Loading products...")
df_prod.to_sql('products', conn, if_exists='replace', index=False)

print("[*] Loading dim_regions...")
df_regions.to_sql('dim_regions', conn, if_exists='replace', index=False)

print("[*] Loading orders (50,000+ records)...")
df_orders.to_sql('orders', conn, if_exists='replace', index=False)

print("[*] Loading order items (75,000+ records)...")
df_items.to_sql('order_items', conn, if_exists='replace', index=False)

# Create Indexes
print("[*] Creating performance indexes...")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_cust_id ON customers(customer_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_cust_region ON customers(region);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_cust ON orders(customer_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_dt ON orders(order_date);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_orders_delay ON orders(is_delayed);")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_items_ord ON order_items(order_id);")

# Create View
cursor.execute("""
CREATE VIEW IF NOT EXISTS vw_order_analytics AS
SELECT 
    o.order_id,
    o.customer_id,
    c.customer_name,
    c.region,
    c.gender,
    c.acquisition_channel,
    c.is_churned,
    c.rfm_segment,
    o.order_date,
    strftime('%Y', o.order_date) AS order_year,
    strftime('%m', o.order_date) AS order_month,
    strftime('%Y-%m', o.order_date) AS year_month,
    o.order_status,
    o.payment_method,
    o.discount_tier,
    o.discount_percent,
    o.shipping_fee,
    o.gross_subtotal,
    o.discount_amount,
    o.net_amount,
    o.order_cogs,
    o.profit,
    o.estimated_delivery_date,
    o.actual_delivery_date,
    o.delivery_delay_days,
    o.is_delayed
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id;
""")

conn.commit()

# Verify counts
cursor.execute("SELECT COUNT(*) FROM customers;")
c_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM orders;")
o_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM order_items;")
i_count = cursor.fetchone()[0]

print(f"[+] Successfully loaded SQLite Database!")
print(f"    - Customers: {c_count:,}")
print(f"    - Orders: {o_count:,}")
print(f"    - Order Items: {i_count:,}")

conn.close()

-- =====================================================================
-- E-COMMERCE SALES & CHURN ANALYTICS DATABASE SCHEMA (PostgreSQL)
-- =====================================================================

DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS customers CASCADE;
DROP TABLE IF EXISTS dim_regions CASCADE;

-- 1. Customers Table
CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    gender VARCHAR(30),
    region VARCHAR(30) NOT NULL,
    acquisition_channel VARCHAR(50) NOT NULL,
    signup_date DATE NOT NULL,
    loyalty_tier VARCHAR(50),
    is_churned SMALLINT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_customers_region ON customers(region);
CREATE INDEX idx_customers_churn ON customers(is_churned);
CREATE INDEX idx_customers_signup ON customers(signup_date);

-- 2. Products Table
CREATE TABLE products (
    product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    category VARCHAR(50) NOT NULL,
    base_unit_price NUMERIC(10, 2) NOT NULL CHECK (base_unit_price >= 0),
    cogs NUMERIC(10, 2) NOT NULL CHECK (cogs >= 0)
);

CREATE INDEX idx_products_category ON products(category);

-- 3. Regions Benchmark Table
CREATE TABLE dim_regions (
    region VARCHAR(30) PRIMARY KEY,
    target_sales_2025 NUMERIC(12, 2) NOT NULL,
    regional_manager VARCHAR(100) NOT NULL
);

-- 4. Orders Fact Table
CREATE TABLE orders (
    order_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL REFERENCES customers(customer_id),
    order_date DATE NOT NULL,
    order_status VARCHAR(30) NOT NULL,
    payment_method VARCHAR(50) NOT NULL,
    discount_tier VARCHAR(30) NOT NULL,
    discount_percent NUMERIC(5, 4) DEFAULT 0.0,
    shipping_fee NUMERIC(8, 2) DEFAULT 0.0,
    gross_subtotal NUMERIC(10, 2) NOT NULL,
    discount_amount NUMERIC(10, 2) DEFAULT 0.0,
    net_amount NUMERIC(10, 2) NOT NULL,
    order_cogs NUMERIC(10, 2) NOT NULL,
    profit NUMERIC(10, 2) NOT NULL,
    estimated_delivery_date DATE,
    actual_delivery_date DATE,
    delivery_delay_days INTEGER,
    is_delayed SMALLINT DEFAULT 0
);

CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_orders_status ON orders(order_status);
CREATE INDEX idx_orders_delayed ON orders(is_delayed);
CREATE INDEX idx_orders_discount_tier ON orders(discount_tier);

-- 5. Order Items Table
CREATE TABLE order_items (
    order_item_id VARCHAR(20) PRIMARY KEY,
    order_id VARCHAR(20) NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    product_id VARCHAR(20) NOT NULL REFERENCES products(product_id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10, 2) NOT NULL,
    gross_amount NUMERIC(10, 2) NOT NULL,
    discount_percent NUMERIC(5, 4) DEFAULT 0.0,
    discount_amount NUMERIC(10, 2) DEFAULT 0.0,
    net_amount NUMERIC(10, 2) NOT NULL,
    item_cogs NUMERIC(10, 2) NOT NULL
);

CREATE INDEX idx_order_items_order ON order_items(order_id);
CREATE INDEX idx_order_items_product ON order_items(product_id);

-- View: Consolidated Orders Analytics
CREATE OR REPLACE VIEW vw_order_analytics AS
SELECT 
    o.order_id,
    o.customer_id,
    c.customer_name,
    c.region,
    c.gender,
    c.acquisition_channel,
    c.is_churned,
    o.order_date,
    EXTRACT(YEAR FROM o.order_date) AS order_year,
    EXTRACT(MONTH FROM o.order_date) AS order_month,
    TO_CHAR(o.order_date, 'YYYY-MM') AS year_month,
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

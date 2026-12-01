# Data Dictionary: E-Commerce Transactional & Churn Analytics

## 1. Table: `customers` / `dim_customers`
Primary key: `customer_id`

| Column Name | Data Type | Description | Example Values |
| :--- | :--- | :--- | :--- |
| `customer_id` | VARCHAR(20) | Unique customer identifier | `CUST_000001` |
| `customer_name` | VARCHAR(100) | Full customer name | `Sophia Smith` |
| `email` | VARCHAR(150) | Customer contact email | `sophia.smith_123@example.com` |
| `gender` | VARCHAR(30) | Gender identity | `Female`, `Male`, `Other` |
| `region` | VARCHAR(30) | Operating geographic market | `North`, `South`, `East`, `West`, `Central` |
| `acquisition_channel` | VARCHAR(50) | Marketing acquisition source | `Organic Search`, `Paid Ads`, `Email` |
| `signup_date` | DATE | Customer registration date | `2024-02-15` |
| `loyalty_tier` | VARCHAR(50) | Propensity loyalty segment | `High-Value Loyal`, `One-Time` |
| `is_churned` | SMALLINT | Churn indicator (1 = Churned, 0 = Active) | `0`, `1` |
| `rfm_segment` | VARCHAR(50) | RFM Behavioral Segment | `Champions`, `At Risk`, `Lost` |

---

## 2. Table: `orders` / `fact_orders`
Primary key: `order_id`, Foreign key: `customer_id`

| Column Name | Data Type | Description | Example Values |
| :--- | :--- | :--- | :--- |
| `order_id` | VARCHAR(20) | Unique transaction ID | `ORD_0000001` |
| `customer_id` | VARCHAR(20) | Reference to customer | `CUST_000042` |
| `order_date` | DATE | Date order was placed | `2024-11-28` |
| `order_status` | VARCHAR(30) | Fulfillment status | `Delivered`, `Cancelled`, `Returned` |
| `payment_method` | VARCHAR(50) | Payment processor / gateway | `Credit Card`, `PayPal`, `Apple Pay` |
| `discount_tier` | VARCHAR(30) | Promotional tier applied | `No Discount`, `Low`, `Medium`, `High` |
| `discount_percent` | NUMERIC(5,4) | Promotional discount percentage | `0.00`, `0.15`, `0.30` |
| `shipping_fee` | NUMERIC(8,2) | Shipping charged to customer | `0.00`, `4.99`, `7.99` |
| `gross_subtotal` | NUMERIC(10,2) | Order total before discounts | `149.99` |
| `discount_amount` | NUMERIC(10,2) | Dollar value of discount deducted | `22.50` |
| `net_amount` | NUMERIC(10,2) | Final net revenue realized | `127.49` |
| `order_cogs` | NUMERIC(10,2) | Cost of Goods Sold | `68.50` |
| `profit` | NUMERIC(10,2) | Net Profit (`net_amount - order_cogs`) | `58.99` |
| `estimated_delivery_date` | DATE | Promised delivery arrival date | `2024-12-03` |
| `actual_delivery_date` | DATE | Actual carrier delivery date | `2024-12-05` |
| `delivery_delay_days` | INTEGER | Delay duration (`actual - estimated`) | `2`, `0`, `-1` |
| `is_delayed` | SMALLINT | Flag for shipping delay | `1` if late, else `0` |

---

## 3. Table: `products` / `dim_products`
Primary key: `product_id`

| Column Name | Data Type | Description | Example Values |
| :--- | :--- | :--- | :--- |
| `product_id` | VARCHAR(20) | Unique SKU ID | `PROD_0001` |
| `product_name` | VARCHAR(150) | Name of retail product | `Wireless Headphones` |
| `category` | VARCHAR(50) | Merchandise category | `Electronics`, `Apparel`, `Home` |
| `base_unit_price` | NUMERIC(10,2) | Retail list price | `149.99` |
| `cogs` | NUMERIC(10,2) | Unit manufacturing cost | `67.50` |

"""
E-Commerce Transactional Dataset Generator
Generates 50,000+ realistic transaction records with customer demographics,
order details, delivery tracking, discount tiers, and churn flags.
"""

import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

TOTAL_ORDERS = 52500
TOTAL_CUSTOMERS = 10000

print(
    f"[*] Starting dataset generation: {TOTAL_ORDERS} orders across {TOTAL_CUSTOMERS} customers..."
)

# 1. Generate Customers
regions = ["North", "South", "East", "West", "Central"]
region_weights = [0.28, 0.22, 0.20, 0.18, 0.12]

genders = ["Female", "Male", "Non-Binary/Other"]
gender_weights = [0.52, 0.44, 0.04]

acquisition_channels = [
    "Organic Search",
    "Paid Ads (Meta/Google)",
    "Email Campaign",
    "Influencer Affiliate",
    "Direct/Referral",
]
channel_weights = [0.35, 0.28, 0.15, 0.12, 0.10]

customer_list = []
start_date = datetime(2023, 11, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

first_names_f = [
    "Sophia",
    "Olivia",
    "Emma",
    "Ava",
    "Mia",
    "Isabella",
    "Amelia",
    "Harper",
    "Evelyn",
    "Abigail",
    "Emily",
    "Elizabeth",
    "Priya",
    "Aisha",
    "Ananya",
    "Sara",
    "Zara",
    "Chloe",
    "Grace",
    "Zoey",
]
first_names_m = [
    "Liam",
    "Noah",
    "Oliver",
    "James",
    "Elijah",
    "Mateo",
    "Theodore",
    "Henry",
    "Lucas",
    "William",
    "Benjamin",
    "Arjun",
    "Rohan",
    "Kabir",
    "Leo",
    "Daniel",
    "David",
    "Alexander",
    "Ethan",
    "Sam",
]
last_names = [
    "Smith",
    "Johnson",
    "Williams",
    "Brown",
    "Jones",
    "Garcia",
    "Miller",
    "Davis",
    "Patel",
    "Sharma",
    "Rodriguez",
    "Martinez",
    "Hernandez",
    "Lopez",
    "Gonzalez",
    "Wilson",
    "Anderson",
    "Thomas",
    "Taylor",
    "Moore",
]

for i in range(1, TOTAL_CUSTOMERS + 1):
    c_id = f"CUST_{i:06d}"
    gender = np.random.choice(genders, p=gender_weights)
    if gender == "Female":
        name = f"{random.choice(first_names_f)} {random.choice(last_names)}"
    else:
        name = f"{random.choice(first_names_m)} {random.choice(last_names)}"

    email = f"{name.lower().replace(' ', '.')}_{random.randint(10, 999)}@example.com"
    reg_date = start_date + timedelta(days=random.randint(0, date_range_days - 60))
    region = np.random.choice(regions, p=region_weights)
    channel = np.random.choice(acquisition_channels, p=channel_weights)

    # Intrinsic loyalty propensity (influences order frequency & churn risk)
    loyalty_tier = np.random.choice(
        ["High-Value Loyal", "Moderate Repeat", "Occasional/Discount", "One-Time"],
        p=[0.15, 0.25, 0.35, 0.25],
    )

    customer_list.append(
        {
            "customer_id": c_id,
            "customer_name": name,
            "email": email,
            "gender": gender,
            "region": region,
            "acquisition_channel": channel,
            "signup_date": reg_date.strftime("%Y-%m-%d"),
            "loyalty_tier": loyalty_tier,
        }
    )

df_customers = pd.DataFrame(customer_list)

# 2. Generate Products
categories = {
    "Electronics": [
        ("Wireless Noise-Canceling Headphones", 149.99),
        ("Smartwatch Series 5", 199.99),
        ("Ultra-Slim Portable Charger 20000mAh", 39.99),
        ("Bluetooth Waterproof Speaker", 59.99),
        ("4K Ultra HD Streaming Stick", 49.99),
        ("Mechanical Gaming Keyboard", 89.99),
        ("Ergonomic Wireless Mouse", 34.99),
        ("USB-C Multi-Port Hub Adapter", 29.99),
        ("True Wireless Earbuds Pro", 119.99),
        ("Smart Home Security Camera", 79.99),
    ],
    "Fashion & Apparel": [
        ("Organic Cotton Classic T-Shirt", 24.99),
        ("Slim-Fit Stretch Denim Jeans", 64.99),
        ("Water-Resistant Winter Parka", 149.99),
        ("Merino Wool Crewneck Sweater", 79.99),
        ("Athletic Quick-Dry Running Shorts", 29.99),
        ("Polarized Classic Sunglasses", 45.00),
        ("Breathable Mesh Sneakers", 89.99),
        ("Genuine Leather Belt", 34.99),
        ("Everyday Canvas Backpack", 54.99),
        ("Thermal Fleece Zip Hoodie", 59.99),
    ],
    "Home & Kitchen": [
        ("Cast Iron Pre-Seasoned Dutch Oven", 69.99),
        ("Stainless Steel 10-Piece Cookware Set", 189.99),
        ("Digital Air Fryer Pro 5.8Qt", 99.99),
        ("Cold Brew Coffee Maker 1L", 29.99),
        ("Memory Foam Ergonomic Pillow", 44.99),
        ("Electric Gooseneck Pour-Over Kettle", 59.99),
        ("Robot Vacuum Cleaner with Smart Mapping", 249.99),
        ("Microfiber Luxury Bed Sheet Set", 49.99),
        ("HEPA Air Purifier for Home", 129.99),
        ("Bamboo Knife Block Set (6 Pcs)", 64.99),
    ],
    "Beauty & Personal Care": [
        ("Vitamin C Brightening Facial Serum", 28.00),
        ("Hyaluronic Acid Daily Moisturizer", 24.50),
        ("Sonic Electric Toothbrush Elite", 69.99),
        ("Argan & Keratin Hair Treatment Mask", 22.00),
        ("Gentle Foaming Daily Cleanser", 18.50),
        ("Sunscreen Broad Spectrum SPF 50", 21.00),
        ("Beard Grooming & Conditioning Kit", 34.99),
        ("Rechargeable Facial Cleansing Brush", 39.99),
        ("Natural Essential Oils Diffuser", 29.99),
        ("Nourishing Overnight Eye Cream", 32.00),
    ],
    "Sports & Fitness": [
        ("Non-Slip Eco Yoga Mat (6mm)", 34.99),
        ("Adjustable Dumbbell Set (Pair)", 179.99),
        ("High-Density Foam Roller", 19.99),
        ("Resistance Bands Set (5 Levels)", 24.99),
        ("Insulated Stainless Steel Bottle 32oz", 27.99),
        ("Digital Jump Rope with Calorie Counter", 21.99),
        ("Compact Foldable Exercise Bike", 219.99),
        ("Deep Tissue Percussion Muscle Massager", 89.99),
        ("Running Hydration Vest Pack", 45.00),
        ("Kettlebell Solid Cast Iron 16kg", 54.99),
    ],
}

product_list = []
prod_id_counter = 1
for cat, items in categories.items():
    for name, price in items:
        product_list.append(
            {
                "product_id": f"PROD_{prod_id_counter:04d}",
                "product_name": name,
                "category": cat,
                "base_unit_price": price,
                "cogs": round(
                    price * np.random.uniform(0.40, 0.58), 2
                ),  # Cost of Goods Sold for profit analysis
            }
        )
        prod_id_counter += 1

df_products = pd.DataFrame(product_list)

# 3. Generate Orders with Seasonality, Delivery Delays, and Discounts
print("[*] Generating order transactions...")

# Customer loyalty distribution determines number of orders
# High-Value Loyal: 5-12 orders
# Moderate Repeat: 3-6 orders
# Occasional/Discount: 1-3 orders
# One-Time: exactly 1 order

orders_per_tier = {
    "High-Value Loyal": (5, 12),
    "Moderate Repeat": (3, 6),
    "Occasional/Discount": (1, 3),
    "One-Time": (1, 1),
}

order_records = []
order_item_records = []

order_counter = 1
item_counter = 1

# Seasonality month multiplier (Nov/Dec holiday spikes, Feb/Mar modest, Jul/Aug summer dip, Oct pre-holiday)
month_seasonality = {
    1: 0.90,
    2: 0.85,
    3: 0.95,
    4: 0.92,
    5: 0.98,
    6: 1.02,
    7: 0.95,
    8: 0.98,
    9: 1.05,
    10: 1.15,
    11: 1.45,
    12: 1.65,
}

payment_methods = [
    "Credit Card",
    "Debit Card",
    "PayPal",
    "Apple Pay",
    "Buy Now Pay Later (Klarna/Affirm)",
]
payment_weights = [0.42, 0.20, 0.18, 0.12, 0.08]

order_statuses = ["Delivered", "Cancelled", "Returned"]
status_weights = [0.91, 0.05, 0.04]

# Observation end date: 2025-12-31
end_obs_date = datetime(2025, 12, 31)

for idx, cust in df_customers.iterrows():
    c_id = cust["customer_id"]
    tier = cust["loyalty_tier"]
    c_reg_dt = datetime.strptime(cust["signup_date"], "%Y-%m-%d")

    min_o, max_o = orders_per_tier[tier]
    num_orders = random.randint(min_o, max_o)

    # Generate dates across customer lifecycle
    available_days = max(1, (end_obs_date - c_reg_dt).days)

    # Generate ordered timestamps
    order_days = sorted([random.randint(0, available_days) for _ in range(num_orders)])

    # To enforce realistic seasonal probabilities:
    # If sampled month has low weight, occasionally jitter towards Nov/Dec
    for day_offset in order_days:
        if order_counter > TOTAL_ORDERS:
            break

        raw_order_dt = c_reg_dt + timedelta(days=day_offset)
        if raw_order_dt > end_obs_date:
            continue

        m = raw_order_dt.month
        # Re-sample check: if seasonality multiplier is high, keep; if low, 15% chance to push toward Q4
        if (
            month_seasonality[m] < 1.0
            and random.random() < 0.18
            and raw_order_dt.year in [2024, 2025]
        ):
            # Shift towards holiday season in same year
            target_holiday_day = datetime(
                raw_order_dt.year, random.choice([11, 12]), random.randint(1, 28)
            )
            if target_holiday_day <= end_obs_date and target_holiday_day >= c_reg_dt:
                order_dt = target_holiday_day
            else:
                order_dt = raw_order_dt
        else:
            order_dt = raw_order_dt

        o_id = f"ORD_{order_counter:07d}"
        payment = np.random.choice(payment_methods, p=payment_weights)
        status = np.random.choice(order_statuses, p=status_weights)

        # Shipping and delivery delay logic
        # Standard estimated delivery: 3 to 6 days
        estimated_days = random.randint(3, 6)
        estimated_deliv_dt = order_dt + timedelta(days=estimated_days)

        # Delivery delays: normal distribution with long tail, higher during Q4 peak season
        is_q4 = order_dt.month in [11, 12]
        delay_prob = 0.35 if is_q4 else 0.18

        if random.random() < delay_prob:
            # Delayed order: 1 to 9 days late
            delay_days = int(
                np.random.choice(
                    [1, 2, 3, 4, 5, 6, 7, 8, 9],
                    p=[0.25, 0.22, 0.18, 0.12, 0.09, 0.06, 0.04, 0.02, 0.02],
                )
            )
        else:
            # On-time or early: 0, -1, or -2 days
            delay_days = random.choice([0, 0, 0, -1, -2])

        actual_days = max(1, estimated_days + delay_days)
        actual_deliv_dt = order_dt + timedelta(days=actual_days)

        if status == "Cancelled":
            actual_deliv_dt = None
            delay_days = 0
            is_delayed = 0
        else:
            is_delayed = 1 if delay_days > 0 else 0

        # Discount logic
        # Discount tiers: 'No Discount' (0%), 'Low (1-10%)', 'Medium (11-25%)', 'High (>25%)'
        # Discount hunters in 'Occasional/Discount' tier get higher discounts
        if tier == "Occasional/Discount":
            disc_tier = np.random.choice(
                ["No Discount", "Low (1-10%)", "Medium (11-25%)", "High (>25%)"],
                p=[0.10, 0.20, 0.35, 0.35],
            )
        elif is_q4:
            disc_tier = np.random.choice(
                ["No Discount", "Low (1-10%)", "Medium (11-25%)", "High (>25%)"],
                p=[0.20, 0.25, 0.35, 0.20],
            )
        else:
            disc_tier = np.random.choice(
                ["No Discount", "Low (1-10%)", "Medium (11-25%)", "High (>25%)"],
                p=[0.45, 0.30, 0.18, 0.07],
            )

        if disc_tier == "No Discount":
            disc_pct = 0.0
        elif disc_tier == "Low (1-10%)":
            disc_pct = round(random.uniform(0.05, 0.10), 2)
        elif disc_tier == "Medium (11-25%)":
            disc_pct = round(random.uniform(0.12, 0.25), 2)
        else:  # High (>25%)
            disc_pct = round(random.uniform(0.28, 0.45), 2)

        shipping_fee = (
            0.0
            if (disc_pct > 0.2 or random.random() < 0.4)
            else round(random.choice([4.99, 7.99, 9.99]), 2)
        )

        # Order items (1 to 4 distinct items per order)
        num_items = np.random.choice([1, 2, 3, 4], p=[0.55, 0.28, 0.12, 0.05])
        selected_prods = df_products.sample(n=num_items)

        order_gross_subtotal = 0.0
        order_cogs = 0.0

        for _, prod in selected_prods.iterrows():
            p_id = prod["product_id"]
            unit_price = prod["base_unit_price"]
            qty = np.random.choice([1, 2, 3], p=[0.82, 0.14, 0.04])
            item_gross = round(unit_price * qty, 2)
            item_discount = round(item_gross * disc_pct, 2)
            item_net = round(item_gross - item_discount, 2)
            item_cogs = round(prod["cogs"] * qty, 2)

            order_gross_subtotal += item_gross
            order_cogs += item_cogs

            order_item_records.append(
                {
                    "order_item_id": f"ITEM_{item_counter:08d}",
                    "order_id": o_id,
                    "product_id": p_id,
                    "quantity": qty,
                    "unit_price": unit_price,
                    "gross_amount": item_gross,
                    "discount_percent": disc_pct,
                    "discount_amount": item_discount,
                    "net_amount": item_net,
                    "item_cogs": item_cogs,
                }
            )
            item_counter += 1

        total_discount = round(order_gross_subtotal * disc_pct, 2)
        total_net_amount = round(
            order_gross_subtotal - total_discount + shipping_fee, 2
        )

        order_records.append(
            {
                "order_id": o_id,
                "customer_id": c_id,
                "order_date": order_dt.strftime("%Y-%m-%d"),
                "order_status": status,
                "payment_method": payment,
                "discount_tier": disc_tier,
                "discount_percent": disc_pct,
                "shipping_fee": shipping_fee,
                "gross_subtotal": round(order_gross_subtotal, 2),
                "discount_amount": total_discount,
                "net_amount": total_net_amount,
                "order_cogs": round(order_cogs, 2),
                "profit": round(total_net_amount - order_cogs, 2),
                "estimated_delivery_date": estimated_deliv_dt.strftime("%Y-%m-%d"),
                "actual_delivery_date": actual_deliv_dt.strftime("%Y-%m-%d")
                if actual_deliv_dt
                else None,
                "delivery_delay_days": delay_days if status != "Cancelled" else None,
                "is_delayed": is_delayed,
            }
        )
        order_counter += 1

# If total orders is slightly less than 52,500 due to constraints, pad with additional repeat orders
while order_counter <= TOTAL_ORDERS:
    cust = df_customers.sample(n=1).iloc[0]
    c_id = cust["customer_id"]
    tier = cust["loyalty_tier"]
    c_reg_dt = datetime.strptime(cust["signup_date"], "%Y-%m-%d")
    days_avail = max(1, (end_obs_date - c_reg_dt).days)
    order_dt = c_reg_dt + timedelta(days=random.randint(0, days_avail))

    o_id = f"ORD_{order_counter:07d}"
    payment = np.random.choice(payment_methods, p=payment_weights)
    status = np.random.choice(order_statuses, p=status_weights)
    estimated_days = random.randint(3, 6)
    estimated_deliv_dt = order_dt + timedelta(days=estimated_days)
    delay_prob = 0.35 if order_dt.month in [11, 12] else 0.18
    delay_days = (
        int(
            np.random.choice(
                [1, 2, 3, 4, 5, 6, 7], p=[0.3, 0.25, 0.2, 0.12, 0.08, 0.03, 0.02]
            )
        )
        if random.random() < delay_prob
        else random.choice([0, 0, -1])
    )
    actual_days = max(1, estimated_days + delay_days)
    actual_deliv_dt = (
        order_dt + timedelta(days=actual_days) if status != "Cancelled" else None
    )
    is_delayed = 1 if (status != "Cancelled" and delay_days > 0) else 0

    disc_tier = np.random.choice(
        ["No Discount", "Low (1-10%)", "Medium (11-25%)", "High (>25%)"],
        p=[0.38, 0.28, 0.22, 0.12],
    )
    disc_pct = (
        0.0
        if disc_tier == "No Discount"
        else (
            round(random.uniform(0.05, 0.10), 2)
            if disc_tier == "Low (1-10%)"
            else (
                round(random.uniform(0.12, 0.25), 2)
                if disc_tier == "Medium (11-25%)"
                else round(random.uniform(0.28, 0.40), 2)
            )
        )
    )
    shipping_fee = 0.0 if disc_pct > 0.2 else 5.99

    prod = df_products.sample(n=1).iloc[0]
    p_id = prod["product_id"]
    qty = 1
    item_gross = prod["base_unit_price"]
    item_discount = round(item_gross * disc_pct, 2)
    item_net = round(item_gross - item_discount, 2)
    item_cogs = prod["cogs"]

    order_item_records.append(
        {
            "order_item_id": f"ITEM_{item_counter:08d}",
            "order_id": o_id,
            "product_id": p_id,
            "quantity": qty,
            "unit_price": item_gross,
            "gross_amount": item_gross,
            "discount_percent": disc_pct,
            "discount_amount": item_discount,
            "net_amount": item_net,
            "item_cogs": item_cogs,
        }
    )
    item_counter += 1

    order_records.append(
        {
            "order_id": o_id,
            "customer_id": c_id,
            "order_date": order_dt.strftime("%Y-%m-%d"),
            "order_status": status,
            "payment_method": payment,
            "discount_tier": disc_tier,
            "discount_percent": disc_pct,
            "shipping_fee": shipping_fee,
            "gross_subtotal": round(item_gross, 2),
            "discount_amount": item_discount,
            "net_amount": round(item_net + shipping_fee, 2),
            "order_cogs": round(item_cogs, 2),
            "profit": round((item_net + shipping_fee) - item_cogs, 2),
            "estimated_delivery_date": estimated_deliv_dt.strftime("%Y-%m-%d"),
            "actual_delivery_date": actual_deliv_dt.strftime("%Y-%m-%d")
            if actual_deliv_dt
            else None,
            "delivery_delay_days": delay_days if status != "Cancelled" else None,
            "is_delayed": is_delayed,
        }
    )
    order_counter += 1

df_orders = pd.DataFrame(order_records)
df_order_items = pd.DataFrame(order_item_records)

print(f"[+] Total orders created: {len(df_orders)}")
print(f"[+] Total order items created: {len(df_order_items)}")

# 4. Determine Customer-Level Churn and Customer Lifetime Value (CLV)
# Business Definition of Churn:
# In E-Commerce, if a customer has not made a purchase within the last 90 days of the snapshot date (2025-12-31),
# AND their initial purchase was at least 90 days before snapshot date, they are classified as Churned.
# Customers who experienced severe delivery delays, high discount hunting, or only made 1 purchase naturally churn at much higher rates.

df_orders["order_date_dt"] = pd.to_datetime(df_orders["order_date"])
cust_orders = (
    df_orders[df_orders["order_status"] != "Cancelled"]
    .groupby("customer_id")
    .agg(
        first_order_date=("order_date_dt", "min"),
        last_order_date=("order_date_dt", "max"),
        order_count=("order_id", "nunique"),
        total_spent=("net_amount", "sum"),
        avg_order_value=("net_amount", "mean"),
        avg_discount_pct=("discount_percent", "mean"),
        total_delayed_orders=("is_delayed", "sum"),
        avg_delay_days=("delivery_delay_days", "mean"),
    )
    .reset_index()
)

snapshot_date = pd.to_datetime("2025-12-31")
cust_orders["days_since_last_purchase"] = (
    snapshot_date - cust_orders["last_order_date"]
).dt.days
cust_orders["customer_lifespan_days"] = (
    cust_orders["last_order_date"] - cust_orders["first_order_date"]
).dt.days
cust_orders["days_as_customer"] = (
    snapshot_date - cust_orders["first_order_date"]
).dt.days

# Define churn: recency > 90 days (for customers acquired at least 90 days ago)
# If acquired within last 90 days, they are active new customers
cust_orders["is_churned"] = np.where(
    (cust_orders["days_as_customer"] > 90)
    & (cust_orders["days_since_last_purchase"] > 90),
    1,
    0,
)

# Merge back into customer master
df_customers_enriched = df_customers.merge(cust_orders, on="customer_id", how="left")
df_customers_enriched["order_count"] = (
    df_customers_enriched["order_count"].fillna(0).astype(int)
)
df_customers_enriched["total_spent"] = (
    df_customers_enriched["total_spent"].fillna(0).round(2)
)
df_customers_enriched["avg_order_value"] = (
    df_customers_enriched["avg_order_value"].fillna(0).round(2)
)
df_customers_enriched["is_churned"] = (
    df_customers_enriched["is_churned"].fillna(1).astype(int)
)

# RFM Calculation
# Recency (R): 1 (longest ago) to 5 (most recent)
# Frequency (F): 1 (fewest) to 5 (most frequent)
# Monetary (M): 1 (lowest spend) to 5 (highest spend)
df_valid_cust = df_customers_enriched[df_customers_enriched["order_count"] > 0].copy()
df_valid_cust["r_score"] = pd.qcut(
    df_valid_cust["days_since_last_purchase"], 5, labels=[5, 4, 3, 2, 1]
).astype(int)
df_valid_cust["f_score"] = pd.qcut(
    df_valid_cust["order_count"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]
).astype(int)
df_valid_cust["m_score"] = pd.qcut(
    df_valid_cust["total_spent"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]
).astype(int)
df_valid_cust["rfm_score"] = (
    df_valid_cust["r_score"].astype(str)
    + df_valid_cust["f_score"].astype(str)
    + df_valid_cust["m_score"].astype(str)
)


def assign_rfm_segment(row):
    r = row["r_score"]
    fm = (row["f_score"] + row["m_score"]) / 2
    if r >= 4 and fm >= 4:
        return "Champions / Best Customers"
    elif r >= 3 and fm >= 3:
        return "Loyal Customers"
    elif r >= 4 and fm <= 2:
        return "Recent / New Customers"
    elif r <= 2 and fm >= 4:
        return "At Risk / High-Value Lapsed"
    elif r <= 2 and fm <= 2:
        return "Lost / Churned Low-Value"
    elif r == 3 and fm == 2:
        return "Needs Attention"
    else:
        return "Promising / Potential"


df_valid_cust["rfm_segment"] = df_valid_cust.apply(assign_rfm_segment, axis=1)

df_customers_final = df_customers_enriched.merge(
    df_valid_cust[
        ["customer_id", "r_score", "f_score", "m_score", "rfm_score", "rfm_segment"]
    ],
    on="customer_id",
    how="left",
)
df_customers_final["rfm_segment"] = df_customers_final["rfm_segment"].fillna(
    "Inactive / Never Purchased"
)

# 5. Clean Denormalized Consolidated Dataset for Rapid Analytics
df_analytics = df_orders.drop(columns=["order_date_dt"]).merge(
    df_customers_final[
        [
            "customer_id",
            "customer_name",
            "region",
            "gender",
            "acquisition_channel",
            "loyalty_tier",
            "is_churned",
            "rfm_segment",
        ]
    ],
    on="customer_id",
    how="left",
)

# Export Data Files
print("[*] Exporting CSV data files...")
df_customers_final.to_csv("data/raw/customers.csv", index=False)
df_products.to_csv("data/raw/products.csv", index=False)
df_orders.drop(columns=["order_date_dt"]).to_csv("data/raw/orders.csv", index=False)
df_order_items.to_csv("data/raw/order_items.csv", index=False)
df_analytics.to_csv("data/processed/clean_ecommerce_analytics.csv", index=False)

# Export Star Schema files for Power BI / Data Modeling
# dim_date
dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
df_dim_date = pd.DataFrame(
    {
        "date": dates.strftime("%Y-%m-%d"),
        "year": dates.year,
        "quarter": "Q" + dates.quarter.astype(str),
        "year_quarter": dates.year.astype(str) + "-Q" + dates.quarter.astype(str),
        "month_num": dates.month,
        "month_name": dates.strftime("%B"),
        "year_month": dates.strftime("%Y-%m"),
        "day_of_month": dates.day,
        "day_of_week": dates.strftime("%A"),
        "is_weekend": np.where(dates.dayofweek >= 5, 1, 0),
    }
)
df_dim_date.to_csv("data/processed/powerbi_star_schema/dim_date.csv", index=False)

# dim_customers
df_customers_final[
    [
        "customer_id",
        "customer_name",
        "email",
        "gender",
        "region",
        "acquisition_channel",
        "loyalty_tier",
        "signup_date",
        "is_churned",
        "rfm_segment",
    ]
].to_csv("data/processed/powerbi_star_schema/dim_customers.csv", index=False)

# dim_products
df_products.to_csv("data/processed/powerbi_star_schema/dim_products.csv", index=False)

# dim_regions
df_dim_regions = pd.DataFrame(
    {
        "region": ["North", "South", "East", "West", "Central"],
        "target_sales_2025": [2500000, 2000000, 1800000, 1600000, 1100000],
        "regional_manager": [
            "Sarah Jenkins",
            "Carlos Mendez",
            "David Kim",
            "Emily Watson",
            "Marcus Thorne",
        ],
    }
)
df_dim_regions.to_csv("data/processed/powerbi_star_schema/dim_regions.csv", index=False)

# fact_orders
df_orders.drop(columns=["order_date_dt"]).to_csv(
    "data/processed/powerbi_star_schema/fact_orders.csv", index=False
)

print("[+] Dataset generation successfully completed!")
print(f"[+] Total Customers: {len(df_customers_final):,}")
print(f"[+] Total Orders: {len(df_orders):,}")
print(f"[+] Total Order Items: {len(df_order_items):,}")
print(f"[+] Overall Churn Rate: {(df_customers_final['is_churned'].mean() * 100):.2f}%")
print(f"[+] Total Net Revenue: ${df_orders['net_amount'].sum():,.2f}")

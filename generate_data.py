import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# -----------------------------
# Generate Customers Data
# -----------------------------

customers = []

for customer_id in range(1, 101):

    customers.append({
        "customer_id": customer_id,
        "customer_name": fake.name(),
        "gender": random.choice(["M", "F"]),
        "age": random.randint(18, 60)
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    "data/raw/customers.csv",
    index=False
)

print("customers.csv generated")


# -----------------------------
# Generate Products Data
# -----------------------------

product_categories = [
    "Electronics",
    "Fashion",
    "Accessories",
    "Home",
    "Sports"
]

products = []

for product_id in range(1001, 1031):

    products.append({
        "product_id": product_id,
        "product_name": fake.word().capitalize(),
        "category": random.choice(product_categories)
    })

products_df = pd.DataFrame(products)

products_df.to_csv(
    "data/raw/products.csv",
    index=False
)

print("products.csv generated")


# -----------------------------
# Generate Orders Data
# -----------------------------

payment_types = [
    "UPI",
    "Card",
    "Cash",
    "NetBanking"
]

cities = [
    "Pune",
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Chennai",
    "Hyderabad"
]

orders = []

start_date = datetime(2025, 1, 1)

for order_id in range(1, 2001):

    quantity = random.randint(1, 5)

    price = random.randint(100, 5000)

    order_date = start_date + timedelta(
        days=random.randint(0, 90)
    )

    orders.append({
        "order_id": order_id,
        "customer_id": random.randint(1, 100),
        "product_id": random.randint(1001, 1030),
        "quantity": quantity,
        "price": price,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "payment_type": random.choice(payment_types),
        "city": random.choice(cities)
    })

orders_df = pd.DataFrame(orders)

# Add bad records intentionally

orders_df.loc[5, "customer_id"] = None
orders_df.loc[10, "quantity"] = 0
orders_df.loc[15, "price"] = -500

orders_df.to_csv(
    "data/raw/orders.csv",
    index=False
)

print("orders.csv generated")

print("All datasets generated successfully")
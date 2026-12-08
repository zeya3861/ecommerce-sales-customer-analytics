
import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Reproducible data generation
random.seed(42)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Dataset sizes
TOTAL_CUSTOMERS = 500
TOTAL_PRODUCTS = 100
TOTAL_ORDERS = 5000

# Sample data
first_names = [
    "Aarav", "Rahul", "Mohammed", "Priya", "Neha",
    "Aisha", "Rohit", "Ananya", "Arjun", "Fatima",
    "Vikram", "Sneha", "Imran", "Pooja", "Karan"
]

last_names = [
    "Sharma", "Khan", "Verma", "Patel", "Singh",
    "Reddy", "Gupta", "Ali", "Yadav", "Das"
]

cities = [
    "Hyderabad", "Delhi", "Mumbai", "Bengaluru",
    "Chennai", "Lucknow", "Pune", "Kolkata",
    "Jaipur", "Ahmedabad", "Noida", "Bhopal"
]

categories = [
    "Electronics", "Clothing", "Books",
    "Home Appliances", "Beauty", "Sports"
]

payment_methods = [
    "UPI", "Credit Card", "Debit Card",
    "Net Banking", "Cash on Delivery"
]

product_names = {
    "Electronics": ["Smartphone", "Laptop", "Headphones", "Smartwatch"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Shirt"],
    "Books": ["Python Guide", "SQL Handbook", "Data Analytics", "Novel"],
    "Home Appliances": ["Mixer", "Microwave", "Fan", "Vacuum Cleaner"],
    "Beauty": ["Face Wash", "Moisturizer", "Perfume", "Sunscreen"],
    "Sports": ["Cricket Bat", "Football", "Yoga Mat", "Dumbbells"]
}


def random_date(start_date, end_date):
    days = (end_date - start_date).days
    return start_date + timedelta(days=random.randint(0, days))


# --------------------------------
# 1. GENERATE CUSTOMERS
# --------------------------------

customers = []

for customer_id in range(1, TOTAL_CUSTOMERS + 1):
    name = (
        random.choice(first_names) + " " +
        random.choice(last_names)
    )

    customers.append({
        "customer_id": customer_id,
        "customer_name": name,
        "city": random.choice(cities),
        "registration_date": random_date(
            date(2023, 1, 1),
            date(2025, 12, 31)
        )
    })

with open(DATA_DIR / "customers.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=customers[0].keys())
    writer.writeheader()
    writer.writerows(customers)


# --------------------------------
# 2. GENERATE PRODUCTS
# --------------------------------

products = []

for product_id in range(1, TOTAL_PRODUCTS + 1):
    category = random.choice(categories)

    products.append({
        "product_id": product_id,
        "product_name": random.choice(product_names[category]),
        "category": category,
        "price": round(random.uniform(199, 75000), 2)
    })

with open(DATA_DIR / "products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=products[0].keys())
    writer.writeheader()
    writer.writerows(products)


# --------------------------------
# 3. GENERATE ORDERS
# --------------------------------

orders = []
order_items = []
payments = []

statuses = [
    "Delivered", "Shipped", "Processing",
    "Cancelled", "Returned"
]

status_weights = [65, 12, 10, 8, 5]

for order_id in range(1, TOTAL_ORDERS + 1):

    customer = random.choice(customers)

    order_date = random_date(
        max(customer["registration_date"], date(2024, 1, 1)),
        date(2026, 11, 30)
    )

    status = random.choices(
        statuses,
        weights=status_weights,
        k=1
    )[0]

    orders.append({
        "order_id": order_id,
        "customer_id": customer["customer_id"],
        "order_date": order_date,
        "status": status
    })

    # Generate 1 to 5 items per order
    number_of_items = random.randint(1, 5)
    selected_products = random.sample(products, number_of_items)

    order_total = 0

    for product in selected_products:
        quantity = random.randint(1, 4)
        item_amount = product["price"] * quantity
        order_total += item_amount

        order_items.append({
            "item_id": len(order_items) + 1,
            "order_id": order_id,
            "product_id": product["product_id"],
            "quantity": quantity
        })

    # Cancelled orders do not receive payment records
    if status != "Cancelled":
        payments.append({
            "payment_id": len(payments) + 1,
            "order_id": order_id,
            "amount": round(order_total, 2),
            "payment_method": random.choice(payment_methods)
        })


# --------------------------------
# 4. SAVE ORDERS
# --------------------------------

with open(DATA_DIR / "orders.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=orders[0].keys())
    writer.writeheader()
    writer.writerows(orders)


# --------------------------------
# 5. SAVE ORDER ITEMS
# --------------------------------

with open(DATA_DIR / "order_items.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=order_items[0].keys())
    writer.writeheader()
    writer.writerows(order_items)


# --------------------------------
# 6. SAVE PAYMENTS
# --------------------------------

with open(DATA_DIR / "payments.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=payments[0].keys())
    writer.writeheader()
    writer.writerows(payments)


# --------------------------------
# FINAL SUMMARY
# --------------------------------

print("E-COMMERCE DATA GENERATION COMPLETED!")
print("--------------------------------------")
print(f"Customers:   {len(customers)}")
print(f"Products:    {len(products)}")
print(f"Orders:      {len(orders)}")
print(f"Order Items: {len(order_items)}")
print(f"Payments:    {len(payments)}")
print("--------------------------------------")
print(f"CSV files saved in: {DATA_DIR}")

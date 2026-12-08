
import csv
import mysql.connector
from pathlib import Path

# Project data folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# Connect to MySQL
connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ashraf@3861",
        database="ecommerce_analytics"
    )

    cursor = connection.cursor()

    print("Connected to MySQL successfully!")
    print("----------------------------------")

    # Function to read CSV data
    def read_csv(filename):
        file_path = DATA_DIR / filename

        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    # 1. Import Customers
    customers = read_csv("customers.csv")

    customer_data = [
        (
            int(row["customer_id"]),
            row["customer_name"],
            row["city"],
            row["registration_date"]
        )
        for row in customers
    ]

    cursor.executemany(
        """
        INSERT INTO customers
        (customer_id, customer_name, city, registration_date)
        VALUES (%s, %s, %s, %s)
        """,
        customer_data
    )

    print(f"Customers imported: {cursor.rowcount}")

    # 2. Import Products
    products = read_csv("products.csv")

    product_data = [
        (
            int(row["product_id"]),
            row["product_name"],
            row["category"],
            row["price"]
        )
        for row in products
    ]

    cursor.executemany(
        """
        INSERT INTO products
        (product_id, product_name, category, price)
        VALUES (%s, %s, %s, %s)
        """,
        product_data
    )

    print(f"Products imported: {cursor.rowcount}")

    # 3. Import Orders
    orders = read_csv("orders.csv")

    order_data = [
        (
            int(row["order_id"]),
            int(row["customer_id"]),
            row["order_date"],
            row["status"]
        )
        for row in orders
    ]

    cursor.executemany(
        """
        INSERT INTO orders
        (order_id, customer_id, order_date, status)
        VALUES (%s, %s, %s, %s)
        """,
        order_data
    )

    print(f"Orders imported: {cursor.rowcount}")

    # 4. Import Order Items
    order_items = read_csv("order_items.csv")

    order_item_data = [
        (
            int(row["item_id"]),
            int(row["order_id"]),
            int(row["product_id"]),
            int(row["quantity"])
        )
        for row in order_items
    ]

    cursor.executemany(
        """
        INSERT INTO order_items
        (item_id, order_id, product_id, quantity)
        VALUES (%s, %s, %s, %s)
        """,
        order_item_data
    )

    print(f"Order items imported: {cursor.rowcount}")

    # 5. Import Payments
    payments = read_csv("payments.csv")

    payment_data = [
        (
            int(row["payment_id"]),
            int(row["order_id"]),
            row["amount"],
            row["payment_method"]
        )
        for row in payments
    ]

    cursor.executemany(
        """
        INSERT INTO payments
        (payment_id, order_id, amount, payment_method)
        VALUES (%s, %s, %s, %s)
        """,
        payment_data
    )

    print(f"Payments imported: {cursor.rowcount}")

    # Save all imported records
    connection.commit()

    print("----------------------------------")
    print("ALL DATA IMPORTED SUCCESSFULLY!")

except mysql.connector.Error as error:
    if connection and connection.is_connected():
        connection.rollback()

    print("MySQL Error:", error)

except Exception as error:
    if connection and connection.is_connected():
        connection.rollback()

    print("Error:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")


import pandas as pd
from pathlib import Path
from db_connection import get_connection

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

# Create reports folder if it doesn't exist
REPORT_DIR.mkdir(exist_ok=True)

connection = get_connection()

if connection:
    try:
        # Report 1: Monthly Revenue
        monthly_revenue_query = """
        SELECT
            YEAR(o.order_date) AS order_year,
            MONTH(o.order_date) AS order_month,
            COUNT(DISTINCT o.order_id) AS total_orders,
            ROUND(SUM(p.amount), 2) AS monthly_revenue
        FROM orders o
        LEFT JOIN payments p
            ON o.order_id = p.order_id
        GROUP BY YEAR(o.order_date), MONTH(o.order_date)
        ORDER BY order_year, order_month;
        """

        monthly_revenue = pd.read_sql(
            monthly_revenue_query, connection
        )
        monthly_revenue.to_csv(
            REPORT_DIR / "monthly_revenue.csv", index=False
        )

        # Report 2: Customer Spending
        customer_query = """
        SELECT
            c.customer_id,
            c.customer_name,
            c.city,
            COUNT(DISTINCT o.order_id) AS total_orders,
            ROUND(SUM(p.amount), 2) AS total_spending
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        JOIN payments p ON o.order_id = p.order_id
        GROUP BY c.customer_id, c.customer_name, c.city
        ORDER BY total_spending DESC;
        """

        customers = pd.read_sql(customer_query, connection)
        customers.to_csv(
            REPORT_DIR / "customer_spending.csv", index=False
        )

        # Report 3: Product Performance
        product_query = """
        SELECT
            p.product_name,
            p.category,
            SUM(oi.quantity) AS total_quantity,
            ROUND(SUM(oi.quantity * p.price), 2) AS total_sales
        FROM products p
        JOIN order_items oi ON p.product_id = oi.product_id
        GROUP BY p.product_id, p.product_name, p.category
        ORDER BY total_sales DESC;
        """

        products = pd.read_sql(product_query, connection)
        products.to_csv(
            REPORT_DIR / "product_performance.csv", index=False
        )

        # Report 4: Order Status
        status_query = """
        SELECT
            status,
            COUNT(*) AS total_orders,
            ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 2)
                AS percentage
        FROM orders
        GROUP BY status
        ORDER BY total_orders DESC;
        """

        order_status = pd.read_sql(status_query, connection)
        order_status.to_csv(
            REPORT_DIR / "order_status.csv", index=False
        )

        print("ALL REPORTS EXPORTED SUCCESSFULLY!")
        print("Saved location:", REPORT_DIR)

        print("\nFiles created:")
        for file in REPORT_DIR.glob("*.csv"):
            print("-", file.name)

    except Exception as error:
        print("Error:", error)

    finally:
        connection.close()
        print("\nMySQL connection closed.")

else:
    print("Unable to connect to MySQL.")

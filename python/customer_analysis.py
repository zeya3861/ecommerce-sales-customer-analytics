
import pandas as pd
from db_connection import get_connection

print("CUSTOMER ANALYTICS PROJECT")
print("=" * 45)

# Step 1: Connect to MySQL
connection = get_connection()

if connection:

    try:
        cursor = connection.cursor()

        # Step 2: Fetch customer data from MySQL
        query = """
        SELECT
            c.customer_id,
            c.customer_name,
            c.city,
            COUNT(DISTINCT o.order_id) AS total_orders,
            ROUND(COALESCE(SUM(p.amount), 0), 2) AS total_spending
        FROM customers c
        LEFT JOIN orders o
            ON c.customer_id = o.customer_id
        LEFT JOIN payments p
            ON o.order_id = p.order_id
        GROUP BY
            c.customer_id,
            c.customer_name,
            c.city
        ORDER BY total_spending DESC;
        """

        cursor.execute(query)

        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        # Step 3: Convert SQL data into Pandas DataFrame
        df = pd.DataFrame(rows, columns=columns)

        # Step 4: Convert spending into numeric format
        df["total_spending"] = pd.to_numeric(
            df["total_spending"]
        )

        # Step 5: Customer summary
        print("\nCUSTOMER SUMMARY")
        print("-" * 45)

        print("Total Customers:", df["customer_id"].nunique())
        print("Total Customer Orders:", df["total_orders"].sum())

        # Step 6: Top 10 customers by spending
        top_customers = df.nlargest(10, "total_spending")

        print("\nTOP 10 CUSTOMERS BY SPENDING")
        print("-" * 45)

        print(top_customers.to_string(index=False))

        # Step 7: Customer segmentation
        def classify_customer(orders):

            if orders > 10:
                return "Loyal"

            elif orders >= 6:
                return "Regular"

            elif orders >= 2:
                return "Occasional"

            else:
                return "One-time"

        df["customer_segment"] = df["total_orders"].apply(
            classify_customer
        )

        # Step 8: Customer count by segment
        segment_count = (
            df["customer_segment"]
            .value_counts()
            .rename_axis("customer_segment")
            .reset_index(name="total_customers")
        )

        print("\nCUSTOMER SEGMENTATION")
        print("-" * 45)

        print(segment_count.to_string(index=False))

        # Step 9: Revenue by customer segment
        segment_revenue = (
            df.groupby("customer_segment")
            .agg(
                total_customers=("customer_id", "count"),
                total_revenue=("total_spending", "sum"),
                average_spending=("total_spending", "mean")
            )
            .reset_index()
        )

        print("\nREVENUE BY CUSTOMER SEGMENT")
        print("-" * 65)

        print(segment_revenue.to_string(index=False))

        print("\nCUSTOMER ANALYSIS COMPLETED!")

        cursor.close()

    except Exception as error:
        print("An error occurred:", error)

    finally:
        connection.close()
        print("MySQL connection closed.")

else:
    print("Unable to connect to MySQL.")

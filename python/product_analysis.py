
import pandas as pd
from db_connection import get_connection

print("PRODUCT & CATEGORY ANALYTICS")
print("=" * 50)

connection = get_connection()

if connection:

    try:
        cursor = connection.cursor()

        # STEP 1: Fetch product-wise sales
        product_query = """
        SELECT
            p.product_id,
            p.product_name,
            p.category,
            SUM(oi.quantity) AS total_quantity_sold,
            ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
        FROM products p
        JOIN order_items oi
            ON p.product_id = oi.product_id
        GROUP BY
            p.product_id,
            p.product_name,
            p.category
        ORDER BY total_revenue DESC;
        """

        cursor.execute(product_query)

        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        products_df = pd.DataFrame(rows, columns=columns)

        products_df["total_revenue"] = pd.to_numeric(
            products_df["total_revenue"]
        )

        # STEP 2: Top 10 products
        print("\nTOP 10 PRODUCTS BY REVENUE")
        print("-" * 70)

        top_products = products_df.nlargest(10, "total_revenue")

        print(top_products.to_string(index=False))

        # STEP 3: Category-wise sales
        category_query = """
        SELECT
            p.category,
            SUM(oi.quantity) AS total_quantity_sold,
            ROUND(SUM(oi.quantity * p.price), 2) AS total_revenue
        FROM products p
        JOIN order_items oi
            ON p.product_id = oi.product_id
        GROUP BY p.category
        ORDER BY total_revenue DESC;
        """

        cursor.execute(category_query)

        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        category_df = pd.DataFrame(rows, columns=columns)

        category_df["total_revenue"] = pd.to_numeric(
            category_df["total_revenue"]
        )

        # STEP 4: Display category report
        print("\nREVENUE BY PRODUCT CATEGORY")
        print("-" * 70)

        print(category_df.to_string(index=False))

        # STEP 5: Best-performing product
        best_product = products_df.loc[
            products_df["total_revenue"].idxmax()
        ]

        print("\nBEST-PERFORMING PRODUCT")
        print("-" * 50)

        print("Product:", best_product["product_name"])
        print("Category:", best_product["category"])
        print(f"Revenue: ₹{best_product['total_revenue']:,.2f}")

        # STEP 6: Lowest-revenue category
        lowest_category = category_df.loc[
            category_df["total_revenue"].idxmin()
        ]

        print("\nLOWEST-REVENUE CATEGORY")
        print("-" * 50)

        print("Category:", lowest_category["category"])
        print(f"Revenue: ₹{lowest_category['total_revenue']:,.2f}")

        print("\nPRODUCT ANALYSIS COMPLETED!")

        cursor.close()

    except Exception as error:
        print("An error occurred:", error)

    finally:
        connection.close()
        print("MySQL connection closed.")

else:
    print("Unable to connect to MySQL.")

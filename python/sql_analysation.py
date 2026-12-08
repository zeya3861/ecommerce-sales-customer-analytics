
import pandas as pd
from db_connection import get_connection

print("NEW SQL REVENUE ANALYSIS PROGRAM")
print("=" * 40)

# Step 1: Connect to MySQL
connection = get_connection()

if connection:

    try:
        cursor = connection.cursor()

        # Step 2: Fetch monthly revenue from MySQL
        query = """
        SELECT
            YEAR(o.order_date) AS order_year,
            MONTH(o.order_date) AS order_month,
            COUNT(DISTINCT o.order_id) AS total_orders,
            ROUND(SUM(p.amount), 2) AS monthly_revenue
        FROM orders o
        LEFT JOIN payments p
            ON o.order_id = p.order_id
        GROUP BY
            YEAR(o.order_date),
            MONTH(o.order_date)
        ORDER BY
            order_year,
            order_month;
        """

        cursor.execute(query)

        # Step 3: Fetch SQL results
        rows = cursor.fetchall()

        # Step 4: Get column names
        columns = [column[0] for column in cursor.description]

        # Step 5: Convert results into Pandas DataFrame
        df = pd.DataFrame(rows, columns=columns)

        # Step 6: Convert revenue into numeric format
        df["monthly_revenue"] = pd.to_numeric(
            df["monthly_revenue"]
        )

        # Step 7: Calculate business metrics
        total_revenue = df["monthly_revenue"].sum()

        average_revenue = df["monthly_revenue"].mean()

        highest_month = df.loc[
            df["monthly_revenue"].idxmax()
        ]

        lowest_month = df.loc[
            df["monthly_revenue"].idxmin()
        ]

        # Step 8: Display monthly report
        print("\nMONTHLY REVENUE REPORT")
        print("=" * 40)

        print(df.to_string(index=False))

        # Step 9: Display business summary
        print("\nBUSINESS SUMMARY")
        print("=" * 40)

        print(f"Total Revenue: ₹{total_revenue:,.2f}")

        print(
            f"Average Monthly Revenue: "
            f"₹{average_revenue:,.2f}"
        )

        print(
            f"Highest Revenue Month: "
            f"{int(highest_month['order_month'])}/"
            f"{int(highest_month['order_year'])}"
        )

        print(
            f"Highest Revenue: "
            f"₹{highest_month['monthly_revenue']:,.2f}"
        )

        print(
            f"Lowest Revenue Month: "
            f"{int(lowest_month['order_month'])}/"
            f"{int(lowest_month['order_year'])}"
        )

        print(
            f"Lowest Revenue: "
            f"₹{lowest_month['monthly_revenue']:,.2f}"
        )

        print("\nREVENUE ANALYSIS COMPLETED!")

        cursor.close()

    except Exception as error:
        print("An error occurred:", error)

    finally:
        connection.close()
        print("MySQL connection closed.")

else:
    print("Unable to connect to MySQL.")


import pandas as pd
from db_connection import get_connection

print("ORDER & DELIVERY ANALYTICS")
print("=" * 50)

connection = get_connection()

if connection:

    try:
        cursor = connection.cursor()

        # STEP 1: Fetch order status summary
        status_query = """
        SELECT
            status,
            COUNT(*) AS total_orders,
            ROUND(
                COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders),
                2
            ) AS percentage
        FROM orders
        GROUP BY status
        ORDER BY total_orders DESC;
        """

        cursor.execute(status_query)

        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        status_df = pd.DataFrame(rows, columns=columns)

        print("\nORDERS BY STATUS")
        print("-" * 60)
        print(status_df.to_string(index=False))

        # STEP 2: Calculate delivery, cancellation and return rates
        total_orders = status_df["total_orders"].sum()

        delivered = status_df.loc[
            status_df["status"] == "Delivered", "total_orders"
        ].sum()

        cancelled = status_df.loc[
            status_df["status"] == "Cancelled", "total_orders"
        ].sum()

        returned = status_df.loc[
            status_df["status"] == "Returned", "total_orders"
        ].sum()

        delivery_rate = (delivered / total_orders) * 100
        cancellation_rate = (cancelled / total_orders) * 100
        return_rate = (returned / total_orders) * 100

        print("\nORDER PERFORMANCE SUMMARY")
        print("-" * 60)

        print("Total Orders:", total_orders)
        print(f"Delivery Rate: {delivery_rate:.2f}%")
        print(f"Cancellation Rate: {cancellation_rate:.2f}%")
        print(f"Return Rate: {return_rate:.2f}%")

        # STEP 3: Monthly order trends
        monthly_query = """
        SELECT
            YEAR(order_date) AS order_year,
            MONTH(order_date) AS order_month,
            COUNT(*) AS total_orders
        FROM orders
        GROUP BY YEAR(order_date), MONTH(order_date)
        ORDER BY order_year, order_month;
        """

        cursor.execute(monthly_query)

        rows = cursor.fetchall()
        columns = [column[0] for column in cursor.description]

        monthly_df = pd.DataFrame(rows, columns=columns)

        print("\nMONTHLY ORDER TRENDS")
        print("-" * 60)
        print(monthly_df.to_string(index=False))

        # STEP 4: Identify busiest and quietest months
        busiest_month = monthly_df.loc[
            monthly_df["total_orders"].idxmax()
        ]

        quietest_month = monthly_df.loc[
            monthly_df["total_orders"].idxmin()
        ]

        print("\nMONTHLY PERFORMANCE")
        print("-" * 60)

        print(
            f"Busiest Month: "
            f"{int(busiest_month['order_month'])}/"
            f"{int(busiest_month['order_year'])}"
        )

        print("Orders:", busiest_month["total_orders"])

        print(
            f"Quietest Month: "
            f"{int(quietest_month['order_month'])}/"
            f"{int(quietest_month['order_year'])}"
        )

        print("Orders:", quietest_month["total_orders"])

        print("\nORDER ANALYSIS COMPLETED!")

        cursor.close()

    except Exception as error:
        print("An error occurred:", error)

    finally:
        connection.close()
        print("MySQL connection closed.")

else:
    print("Unable to connect to MySQL.")

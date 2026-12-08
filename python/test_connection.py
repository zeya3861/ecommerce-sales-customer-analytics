
from db_connection import get_connection

connection = get_connection()

if connection:
    print("Successfully connected to MySQL!")
    print("Database: ecommerce_analytics")

    connection.close()
    print("MySQL connection closed.")

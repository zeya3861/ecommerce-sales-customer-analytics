# E-Commerce Sales & Customer Analytics

## Project Overview
This project analyses an e-commerce business using MySQL, Python, Pandas, and Matplotlib. It explores sales performance, customer behaviour, product performance, and order delivery trends using synthetic business data.

## Technologies Used
- Python
- MySQL
- SQL
- Pandas
- Matplotlib
- CSV

## Dataset
The project uses synthetic data containing:
- 500 customers
- 100 products
- 5,000 orders
- 15,250 order items
- 4,604 payment records

## Project Structure
```text
ecommerce-sales-customer-analytics/
├── data/
├── python/
├── sql/
├── reports/
│   └── charts/
└── README.md
```

## Analysis Performed

### 1. Revenue Analysis
- Monthly revenue trends
- Total and average monthly revenue
- Highest and lowest revenue months

### 2. Customer Analysis
- Top 10 customers by spending
- Customer segmentation
- Revenue by customer segment
- Customer spending patterns

### 3. Product Analysis
- Top-performing products
- Revenue by product category
- Best and lowest-performing categories

### 4. Order Analysis
- Order status distribution
- Delivery rate
- Cancellation rate
- Return rate
- Monthly order trends

### 5. Data Visualization
Created four charts:
- Monthly revenue trend
- Revenue by product category
- Customer segmentation
- Order status distribution

## Key Business Findings
- Total recorded payment revenue: approximately ₹129.37 crore.
- Total orders: 5,000.
- Delivery rate: 64.10%.
- Cancellation rate: 7.92%.
- Return rate: 4.76%.
- Loyal customers: 221.
- Beauty was the highest-revenue product category based on listed-price sales.

## How to Run
1. Install Python.
2. Install required libraries:
   `pip install pandas matplotlib mysql-connector-python`
3. Create the MySQL database and tables.
4. Import the CSV datasets into MySQL.
5. Configure your local database connection in `db_connection.py`.
6. Run the Python analysis programs from the `python` folder.

## Important Notes
- All data is synthetic and created for learning and portfolio purposes.
- Product sales are estimated using quantity multiplied by listed product price.
- Recorded payment revenue represents payment records and does not account for refunds because a refund table is not included.

## Author
Mohammad Ashraf

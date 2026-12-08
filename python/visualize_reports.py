
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Define project folders
BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = REPORT_DIR / "charts"

CHART_DIR.mkdir(exist_ok=True)

# Load CSV reports
monthly = pd.read_csv(REPORT_DIR / "monthly_revenue.csv")
customers = pd.read_csv(REPORT_DIR / "customer_spending.csv")
products = pd.read_csv(REPORT_DIR / "product_performance.csv")
status = pd.read_csv(REPORT_DIR / "order_status.csv")

# Chart 1: Monthly Revenue Trend
monthly["period"] = (
    monthly["order_year"].astype(str)
    + "-"
    + monthly["order_month"].astype(str).str.zfill(2)
)

plt.figure(figsize=(12, 6))
plt.plot(monthly["period"], monthly["monthly_revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (₹)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_revenue_trend.png")
plt.close()

# Chart 2: Revenue by Product Category
category_revenue = (
    products.groupby("category")["total_sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
category_revenue.plot(kind="bar")
plt.title("Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Estimated Sales (₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHART_DIR / "category_revenue.png")
plt.close()

# Chart 3: Customer Segmentation
customers["segment"] = customers["total_orders"].apply(
    lambda orders:
        "Loyal" if orders > 10
        else "Regular" if orders >= 6
        else "Occasional" if orders >= 2
        else "One-time"
)

segment_counts = customers["segment"].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(
    segment_counts,
    labels=segment_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Customer Segmentation")
plt.tight_layout()
plt.savefig(CHART_DIR / "customer_segmentation.png")
plt.close()

# Chart 4: Order Status Distribution
plt.figure(figsize=(9, 6))
plt.bar(status["status"], status["total_orders"])
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(CHART_DIR / "order_status_distribution.png")
plt.close()

print("ALL CHARTS CREATED SUCCESSFULLY!")
print("Chart location:", CHART_DIR)

for file in CHART_DIR.glob("*.png"):
    print("-", file.name)

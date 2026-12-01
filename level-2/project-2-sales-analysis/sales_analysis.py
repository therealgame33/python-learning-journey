"""
Sales data analysis with pandas.

Reads sales_data.csv, prints a summary that answers the mini-project
questions, and saves a bar chart (sales by country) and a pie chart
(sales by product line).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Save charts without opening a window
import matplotlib.pyplot as plt
import pandas as pd

base_dir = Path(__file__).resolve().parent
csv_path = base_dir / "sales_data.csv"

# Step 1–2: Import pandas and read the CSV file
df = pd.read_csv(csv_path, encoding="latin1")

# Step 3: First 5 records
print("First 5 records:")
print(df.head())
print()

# Step 4: First 10 records
print("First 10 records:")
print(df.head(10))
print()

# Step 5: Last 5 records
print("Last 5 records:")
print(df.tail())
print()

# Step 6: Number of rows and columns
rows, columns = df.shape
print(f"Shape (rows, columns): {df.shape}")
print()

# Step 7: Column names
print("Column names:")
print(list(df.columns))
print()

# Step 8: Dataset information
print("Dataset info:")
df.info()
print()

# Step 9: Statistical summary
print("Statistical summary:")
print(df.describe())
print()

# Steps 10–14: Sales totals
total_sales = df["SALES"].sum()
average_sales = df["SALES"].mean()
highest_sale = df["SALES"].max()
lowest_sale = df["SALES"].min()
total_orders = df["ORDERNUMBER"].count()

print(f"Total sales: {total_sales}")
print(f"Average sales: {average_sales}")
print(f"Highest sale: {highest_sale}")
print(f"Lowest sale: {lowest_sale}")
print(f"Total orders: {total_orders}")
print()

# Step 15: Sales by country
country_sales = df.groupby("COUNTRY")["SALES"].sum()
print("Sales by country:")
print(country_sales)
print()

# Step 16: Top 5 countries
print("Top 5 countries by sales:")
print(country_sales.sort_values(ascending=False).head())
print()

# Step 17: Sales by product line
product_sales = df.groupby("PRODUCTLINE")["SALES"].sum()
print("Sales by product line:")
print(product_sales)
print()

# Step 18: Bar graph — sales by country
plt.figure(figsize=(12, 6))
country_sales.sort_values(ascending=False).plot(kind="bar", color="#2E86AB")
plt.title("Sales by Country")
plt.xlabel("Country")
plt.ylabel("Sales")
plt.tight_layout()
bar_path = base_dir / "sales_by_country.png"
plt.savefig(bar_path)
plt.close()
print(f"Bar chart saved as: {bar_path.name}")

# Step 19: Pie chart — sales by product line
plt.figure(figsize=(8, 8))
product_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Product Line")
plt.ylabel("")
plt.tight_layout()
pie_path = base_dir / "sales_by_product_line.png"
plt.savefig(pie_path)
plt.close()
print(f"Pie chart saved as: {pie_path.name}")

# Step 20: Monthly sales trend
monthly_sales = df.groupby("MONTH_ID")["SALES"].sum()
print()
print("Monthly sales:")
print(monthly_sales)
print()

# Step 21: Line graph
plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
line_path = base_dir / "monthly_sales_trend.png"
plt.savefig(line_path)
plt.close()
print(f"Line chart saved as: {line_path.name}")
print()

# Mini-project answers
top_country = country_sales.idxmax()
bottom_country = country_sales.idxmin()
top_product = product_sales.idxmax()
top_month = monthly_sales.idxmax()
low_month = monthly_sales.idxmin()

print("=" * 50)
print("MINI-PROJECT ANSWERS")
print("=" * 50)
print(f"1. How many rows are in the dataset? {rows}")
print(f"2. How many columns? {columns}")
print(f"3. What is the total sales? {total_sales:,.2f}")
print(f"4. What is the average sales? {average_sales:,.2f}")
print(f"5. Which country has highest sales? {top_country} ({country_sales[top_country]:,.2f})")
print(f"6. Which country has lowest sales? {bottom_country} ({country_sales[bottom_country]:,.2f})")
print(f"7. Which product line sells the most? {top_product} ({product_sales[top_product]:,.2f})")
print(f"8. Which month has highest sales? Month {top_month} ({monthly_sales[top_month]:,.2f})")
print(f"   (Lowest month: Month {low_month})")
print("9. Bar chart: saved as sales_by_country.png")
print("10. Pie chart: saved as sales_by_product_line.png")

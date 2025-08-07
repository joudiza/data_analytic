import pandas as pd

# 1. Load the data
df = pd.read_csv("sales_data.csv")

# 2. Show the first few rows
print("🔍 First 5 rows:")
print(df.head())

# 3. Check for missing values
print("\n❓ Missing values per column:")
print(df.isnull().sum())

# 4. Check for duplicates
print("\n📌 Duplicates:", df.duplicated().sum())

# 5. Create 'total' column (total = quantity * price)
df["total"] = df["quantity"] * df["price"]

# 6. Preview updated data
print("\n🧮 Preview with total column:")
#print(df[["order_id", "product", "quantity", "price", "total"]])
# Calculate total revenue from all orders
total_revenue = df["total"].sum()

print("💰 Total Revenue:", total_revenue)
import matplotlib.pyplot as plt

# Group by city and sum the total sales
sales_by_city = df.groupby("city")["total"].sum().sort_values(ascending=False)

print("🏙️ Sales per city:")
print(sales_by_city)

# Plot bar chart
# plt.figure(figsize=(7, 4))
# sales_by_city.plot(kind='bar', color='mediumseagreen')
# plt.title("Total Sales by City")
# plt.xlabel("City")
# plt.ylabel("Total Revenue")
# plt.xticks(rotation=0)
# plt.tight_layout()
# plt.show()

# Group by product and sum total revenue
sales_by_product = df.groupby("product")["total"].sum().sort_values(ascending=False)

print("📦 Top-selling products by revenue:")
print(sales_by_product)

# Plot bar chart
# plt.figure(figsize=(7, 4))
# sales_by_product.plot(kind='bar', color='steelblue')
# plt.title("Revenue by Product")
# plt.xlabel("Product")
# plt.ylabel("Total Revenue")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()
# Count of orders by payment method
payment_counts = df["payment_method"].value_counts()

# print("💳 Payment method usage:")
# print(payment_counts)

# # Pie chart
# plt.figure(figsize=(5, 5))
# payment_counts.plot(kind='pie', autopct='%1.1f%%', startangle=140, colors=['lightcoral', 'lightblue', 'lightgreen'])
# plt.title("Payment Method Distribution")
# plt.ylabel("")  # Hide y-axis label
# plt.tight_layout()
# plt.show()
# Make sure 'date' is in datetime format
df["date"] = pd.to_datetime(df["date"])

# Group by date and sum total sales
sales_by_date = df.groupby("date")["total"].sum()

print("📅 Sales by date:")
print(sales_by_date)

# Line chart
plt.figure(figsize=(8, 4))
sales_by_date.plot(kind='line', marker='o', color='purple')
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Revenue")
plt.grid(True)
plt.tight_layout()
plt.show()


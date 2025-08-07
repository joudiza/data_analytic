import pandas as pd
import matplotlib.pyplot as plt
# قراءة الملف
df = pd.read_csv("sales.csv")

# عرض أول 5 أسطر
print("📌 أول 5 أسطر:")
print(df.head())

# نضيف عمود جديد فيه مجموع كل طلب
df["total"] = df["quantity"] * df["price"]

# عرض الجدول بعد التعديل
print("📌 order table  ")
print(df[["order_id", "product", "quantity", "price", "total"]])

# حساب المبيعات الكلية
total_sales = df["total"].sum()
print("\n💰   total sales:", total_sales)

# 1. عدد الطلبيات حسب المدينة
city_orders = df["city"].value_counts()
print("🏙️ Number of orders per city")
print(city_orders)

plt.figure(figsize=(6, 4))
city_orders.plot(kind='bar', color='coral')
plt.title("Number of Orders per City")
plt.xlabel("City")
plt.ylabel("Number of Orders")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# قراءة الملف
df = pd.read_csv("students.csv")

# عرض أول المعطيات
# 1. المعدل العام للنقاط
average_score = df["score"].mean()
print("\n📊 المعدل العام:", average_score)

# 2. أعلى نقطة + شكون جابها
max_score = df["score"].max()
print("\n🏆 أعلى نقطة:", max_score)
print("🧑‍🎓 التلميذ/ة:", df[df["score"] == max_score]["name"].values[0])

# 3. أقل نقطة + شكون جابها
min_score = df["score"].min()
print("\n⚠️ أقل نقطة:", min_score)
print("👀 التلميذ/ة:", df[df["score"] == min_score]["name"].values[0])

# 4. عدد التلاميذ حسب المدينة
print("\n🌍 عدد التلاميذ في كل مدينة:")
print(df["city"].value_counts())




# Pie chart: عدد التلاميذ حسب المدينة
city_counts = df["city"].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(city_counts, labels=city_counts.index, autopct='%1.1f%%', startangle=140, colors=['skyblue', 'salmon', 'lightgreen', 'orange'])
plt.title("نسبة التلاميذ في كل مدينة")
plt.axis("equal")
plt.show()

import pandas as pd
import matplotlib.pyplot as plt

# خواندن فایل
df = pd.read_csv("data/generated/monthly_temperature_generated.csv")

# ساخت ستون ترکیبی سال-ماه
df["year_month"] = df["year"].astype(str) + "-" + df["month"].astype(str).str.zfill(2)

# رسم نمودار
plt.figure(figsize=(12, 6))
plt.plot(df["year_month"], df["avg_temp_c"], marker='o', linestyle='-')

# تنظیمات ظاهری (فقط انگلیسی)
plt.title("Monthly Average Temperature")
plt.xlabel("Date (Year-Month)")
plt.ylabel("Avg Temperature (°C)")
plt.xticks(rotation=45)
plt.grid(True)

# بهبود فشردگی نمودار
plt.tight_layout()

# ذخیره و نمایش نمودار خطی
plt.savefig("outputs/figures/monthly_avg_temperature_linechart.png")
plt.show()


# محاسبه میانگین دما برای هر ماه (تمام سال‌ها)
monthly_avg = df.groupby('month')['avg_temp_c'].mean()

# رسم نمودار میله‌ای میانگین دما برای هر ماه
plt.figure(figsize=(8, 5))
monthly_avg.plot(kind='bar', color='skyblue')

plt.title("Average Temperature by Month (All Years)")
plt.xlabel("Month")
plt.ylabel("Avg Temperature (°C)")
plt.xticks(rotation=0)
plt.grid(axis='y')

plt.tight_layout()

# ذخیره نمودار میله‌ای
plt.savefig("outputs/figures/monthly_avg_temperature_barplot.png")
plt.show()
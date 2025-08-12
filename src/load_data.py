import pandas as pd
import random

# تنظیمات اولیه
years = list(range(2020, 2025))
months = list(range(1, 13))
rows = []

# تابع برای تولید دمای معقول بر اساس ماه
def generate_temp(month):
    if month in [12, 1, 2]:        # زمستان
        return round(random.uniform(-5, 5), 1)
    elif month in [3, 4, 5]:       # بهار
        return round(random.uniform(5, 18), 1)
    elif month in [6, 7, 8]:       # تابستان
        return round(random.uniform(18, 35), 1)
    else:                          # پاییز
        return round(random.uniform(5, 18), 1)

# تولید داده‌ها
for year in years:
    for month in months:
        temp = generate_temp(month)
        rows.append([year, month, temp])

# ساخت DataFrame
df = pd.DataFrame(rows, columns=["year", "month", "avg_temp_c"])

# ذخیره فایل CSV
df.to_csv("data/generated/monthly_temperature_generated.csv", index=False)

# نمایش چند سطر اول برای بررسی
print(df.head())



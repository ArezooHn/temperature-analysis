import pandas as pd
import matplotlib.pyplot as plt

# خواندن فایل
df = pd.read_csv("data/monthly_temperature.csv")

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

# نمایش نمودار
plt.show()

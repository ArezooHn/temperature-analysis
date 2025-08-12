import pandas as pd

# مسیر فایل CSV
file_path = 'data/generated/monthly_temperature_generated.csv'

# خواندن فایل به صورت DataFrame
df = pd.read_csv(file_path)

# نمایش ۵ ردیف اول برای بررسی
print(df.head())
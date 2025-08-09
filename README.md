# Monthly Temperature Data Simulation 🌡️

This project generates, analyzes, and visualizes monthly average temperature data over multiple years.

---

## 📁 Project Structure

```
project001/
│
├── data/                 # Input and raw/generated CSV files
│   └── monthly_temperature.csv
│
├── outputs/              # Outputs: charts, cleaned data, reports
│   └── temperature_plot.png
│
├── src/                  # Source Python scripts
│   ├── load_data.py
│   ├── analyze_data.py
│   └── visualize_data.py
│
├── requirements.txt      # Python package dependencies
└── README.md             # Project description and usage guide
```

---

## 🔧 Features

- Generates synthetic temperature data for years 2020–2024
- Saves data as a well-structured CSV
- Computes yearly average temperatures
- Plots temperature trends over time using line charts

---

## 🚀 How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate sample temperature data:
   ```bash
   python src/load_data.py
   ```

3. Analyze the data (e.g., yearly averages):
   ```bash
   python src/analyze_data.py
   ```

4. Visualize the data and save the chart:
   ```bash
   python src/visualize_data.py
   ```

---

## 📊 Sample Output

After running the full pipeline, the following files will be created:

- `data/monthly_temperature.csv` → generated dataset  
- `outputs/temperature_plot.png` → temperature trend chart

---

## 📌 Requirements

- Python 3.10+
- pandas
- matplotlib

---

Developed with ❤️ by Arezoo

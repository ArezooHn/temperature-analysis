# Monthly Temperature Data Simulation 🌡️

This project generates, analyzes, and visualizes monthly average temperature data over multiple years.
All datasets are **synthetically generated** by this script — no external raw data sources are used.

---

## 📁 Project Structure

```
project001/
│
├── data/                       # Data storage
│   ├── raw/                    # Placeholder for raw data (if needed later)
│   └── generated/              # Generated synthetic datasets
│       └── monthly_temperature_generated.csv
│
├── outputs/                    # Outputs: charts, cleaned data, reports
│   └── figures/                # Saved plots
│       └── monthly_avg_temperature_linechart.png
│
├── src/                        # Source Python scripts
│   ├── load_data.py             # Data generation
│   ├── analyze_data.py          # Data analysis
│   └── visualize_data.py        # Data visualization
│
├── requirements.txt             # Python package dependencies
└── README.md                    # Project description and usage guide
```

---

## 🔧 Features

- Generates synthetic monthly average temperature data for years **2020–2024**
- Saves generated dataset to `data/generated/`
- Computes yearly average temperatures
- Plots temperature trends over time using line charts and bar chart
- Saves plots in `outputs/figures/`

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

- **Generated dataset** →  
  `data/generated/monthly_temperature_generated.csv`
  
- **Temperature trend line chart** →  
  `outputs/figures/monthly_avg_temperature_linechart.png`
  `outputs/figures/monthly_avg_temperature_barplot.png`


---

## 📌 Requirements

- Python 3.10+
- pandas
- matplotlib

---

Developed with ❤️ by Arezoo

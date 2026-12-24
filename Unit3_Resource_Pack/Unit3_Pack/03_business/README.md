# Business: Sales Analysis

## Scenario
A stationery shop noted total sales and the best-selling product for each of 30 days in November 2026.

The data is **made up for practice**. It is not from a real organisation.

## Files
| File | What it is |
|---|---|
| `data.csv` | 30 records |
| `business.xlsx` | Data, Analysis (live formulas) and Practice sheets |
| `analysis.py` | The same analysis in Python |

## Columns
- `Date`: day
- `Top_Product`: the product that sold the most units that day
- `Sales_INR`: total sales of the day in rupees

## Excel steps
1. Open the workbook and look at the **Data** sheet.
2. Open **Analysis**. The yellow cells are the answers.
3. Try the **Practice** sheet without looking.

| Question | Formula | Answer |
|---|---|---|
| Average daily sales (mean) | `=AVERAGE(Data!C2:C31)` | ₹27,323 |
| Median daily sales | `=MEDIAN(Data!C2:C31)` | ₹23,900 |
| Most frequent top-selling product | `=INDEX(E2:E6,MATCH(MAX(F2:F6),F2:F6,0))` | Notebook |
| Days it was the top product | `=MAX(F2:F6)` | 11 |

## Python
```bash
pip install pandas matplotlib
python analysis.py
```

```python
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "data.csv")

sales = df["Sales_INR"]
print("Mean daily sales  :", round(sales.mean(), 2))
print("Median daily sales:", sales.median())
print(df["Top_Product"].value_counts())
print("Most frequent top product:", df["Top_Product"].mode().tolist())

plt.hist(df["Sales_INR"], bins=10, edgecolor="white")
plt.axvline(df["Sales_INR"].mean(), color="red", label="Mean")
plt.axvline(df["Sales_INR"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Daily sales (INR)")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)
```

## What the numbers say
- Mean daily sales are **₹27,323**; median daily sales are **₹23,900**.
- Three unusually big days raise the mean, so the median is the better 'normal day' figure.
- **Notebook** was the top product most often (11 days).
- This data counts days at the top, not units sold. To find the most sold product by units you need one row per sale with quantity.

## Practice questions
1. Which figure should you use to plan an ordinary day?
2. Which figure helps to forecast the monthly total?

## Answers
1. The median.
2. The mean, because mean × days gives the total.

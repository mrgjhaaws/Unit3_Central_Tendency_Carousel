# HR: Salary Analysis

## Scenario
HR wants to describe the monthly pay of 25 employees fairly.

The data is **made up for practice**. It is not from a real organisation.

## Files
| File | What it is |
|---|---|
| `data.csv` | 25 records |
| `hr.xlsx` | Data, Analysis (live formulas) and Practice sheets |
| `analysis.py` | The same analysis in Python |

## Columns
- `Emp_ID`: employee code
- `Department`: team
- `Monthly_Salary`: rupees per month

## Excel steps
1. Open the workbook and look at the **Data** sheet.
2. Open **Analysis**. The yellow cells are the answers.
3. Try the **Practice** sheet without looking.

| Question | Formula | Answer |
|---|---|---|
| Average salary (mean) | `=AVERAGE(Data!C2:C26)` | ₹51,560 |
| Median salary | `=MEDIAN(Data!C2:C26)` | ₹32,000 |
| Most frequent salary (mode) | `=MODE(Data!C2:C26)` | ₹30,000 |
| Employees on the mode salary | `=COUNTIF(Data!C2:C26,B4)` | 5 |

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

salary = df["Monthly_Salary"]
print("Mean  :", round(salary.mean(), 2))
print("Median:", salary.median())
print("Mode  :", salary.mode().tolist())
print(salary.value_counts().head())
print("Below the mean:", int((salary < salary.mean()).sum()), "of", len(salary))

plt.hist(df["Monthly_Salary"], bins=10, edgecolor="white")
plt.axvline(df["Monthly_Salary"].mean(), color="red", label="Mean")
plt.axvline(df["Monthly_Salary"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Monthly salary (INR)")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)
```

## What the numbers say
- Mean salary is **₹51,560**, median is **₹32,000** and mode is **₹30,000**.
- A few very high salaries lift the mean. 20 of 25 people earn less than the 'average'.
- For a typical employee, quote the median.

## Practice questions
1. If the highest salary doubles, what happens to the median?
2. What happens to the mean?

## Answers
1. Nothing.
2. It rises by 2,50,000 / 25 = ₹10,000.

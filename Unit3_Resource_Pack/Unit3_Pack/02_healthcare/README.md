# Healthcare: Hospital Data Analysis

## Scenario
A hospital front office recorded age, waiting time and consultation time for 40 patients. It wants to know how long people usually wait and which age group visits most.

The data is **made up for practice**. It is not from a real organisation.

## Files
| File | What it is |
|---|---|
| `data.csv` | 40 records |
| `healthcare.xlsx` | Data, Analysis (live formulas) and Practice sheets |
| `analysis.py` | The same analysis in Python |

## Columns
- `Patient_ID`: record code
- `Age`: years
- `Waiting_Min`: minutes before seeing the doctor
- `Consult_Min`: minutes with the doctor

## Excel steps
1. Open the workbook and look at the **Data** sheet.
2. Open **Analysis**. The yellow cells are the answers.
3. Try the **Practice** sheet without looking.

| Question | Formula | Answer |
|---|---|---|
| Average waiting time (mean) | `=AVERAGE(Data!C2:C41)` | 26.00 min |
| Median waiting time | `=MEDIAN(Data!C2:C41)` | 20.0 min |
| Typical consultation (median) | `=MEDIAN(Data!D2:D41)` | 10.0 min |
| Most frequent consultation (mode) | `=MODE(Data!D2:D41)` | 10 min |
| Most frequent age group | `=INDEX(E2:E6,MATCH(MAX(F2:F6),F2:F6,0))` | 45-59 |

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

bins = [0, 18, 30, 45, 60, 200]
labels = ["0-17", "18-29", "30-44", "45-59", "60+"]
df["Age_Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)

print("Mean waiting  :", round(df["Waiting_Min"].mean(), 2))
print("Median waiting:", df["Waiting_Min"].median())
print("Median consult:", df["Consult_Min"].median())
print("Mode consult  :", df["Consult_Min"].mode().tolist())
print(df["Age_Group"].value_counts().reindex(labels))
print("Most frequent age group:", df["Age_Group"].mode().tolist())

plt.hist(df["Waiting_Min"], bins=10, edgecolor="white")
plt.axvline(df["Waiting_Min"].mean(), color="red", label="Mean")
plt.axvline(df["Waiting_Min"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Waiting time (minutes)")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)
```

## What the numbers say
- Mean wait is **26.00 min** but median wait is **20.0 min**. A few very long waits pull the mean up, so report the median as the usual wait.
- A typical consultation is **10.0 min**.
- The most frequent age group is **45-59** (16 of 40 patients).
- The age groups are not all the same width, so compare counts with care.

## Practice questions
1. Why is the mean wait higher than the median?
2. Is an age group a mean, median or mode question?

## Answers
1. The data is skewed to the right by a few long waits.
2. Mode, because the group is a category.

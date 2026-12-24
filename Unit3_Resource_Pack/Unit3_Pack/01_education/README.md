# Education: Student Performance Analysis

## Scenario
A class teacher has the test marks of 31 students. She wants the class average, the student in the middle and the mark that appears most often.

The data is **made up for practice**. It is not from a real organisation.

## Files
| File | What it is |
|---|---|
| `data.csv` | 31 records |
| `education.xlsx` | Data, Analysis (live formulas) and Practice sheets |
| `analysis.py` | The same analysis in Python |

## Columns
- `Student_ID`: roll code
- `Marks`: score out of 100

## Excel steps
1. Open the workbook and look at the **Data** sheet.
2. Open **Analysis**. The yellow cells are the answers.
3. Try the **Practice** sheet without looking.

| Question | Formula | Answer |
|---|---|---|
| Average marks (mean) | `=AVERAGE(Data!B2:B32)` | 67.77 |
| Middle mark (median) | `=MEDIAN(Data!B2:B32)` | 72 |
| Most frequent mark (mode) | `=MODE(Data!B2:B32)` | 72 |
| Middle-performing student (first match) | `=INDEX(Data!A2:A32,MATCH(B3,Data!B2:B32,0))` | S14 (6 students share this mark) |
| Students who got the mode mark | `=COUNTIF(Data!B2:B32,B4)` | 6 |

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

marks = df["Marks"]
print("Mean  :", round(marks.mean(), 2))
print("Median:", marks.median())
print("Mode  :", marks.mode().tolist())
print("Middle student(s):", df.loc[marks == marks.median(), "Student_ID"].tolist())

plt.hist(df["Marks"], bins=10, edgecolor="white")
plt.axvline(df["Marks"].mean(), color="red", label="Mean")
plt.axvline(df["Marks"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Marks")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)
```

## What the numbers say
- The class average is **67.77**.
- Half the class scored 72 or below and half scored 72 or above.
- 6 students scored **72**, more than any other mark.
- With 31 students (an odd number) the median is the 16th mark in sorted order. 6 students share it, so "the middle student" is a group, not one person.

## Practice questions
1. Which position is the median among 31 sorted marks?
2. Should the teacher report only the mode?

## Answers
1. (31 + 1) / 2 = 16th.
2. No. The mode ignores all the other marks.

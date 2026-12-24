# Slide 25: Scenario 4: salary

## Idea
25 employees, practice data.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `salary` (column A of the Data sheet): 35000, 38000, 65000, 48000, 42000, 30000, 32000, 28000, 90000, 180000, 25000, 40000, 22000, 24000, 32000, 30000, 30000, 250000, 45000, 30000, 55000, 30000, 25000, 28000, 35000

## Tasks
1. Mean salary
2. Median salary
3. Mode salary
4. Employees earning less than the mean

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 51560 | `=AVERAGE(Data!A2:A26)` | `st.mean(salary)` |
| 2 | 32000 | `=MEDIAN(Data!A2:A26)` | `st.median(salary)` |
| 3 | 30000 | `=MODE(Data!A2:A26)` | `st.mode(salary)` |
| 4 | 20 | `=COUNTIF(Data!A2:A26,"<"&AVERAGE(Data!A2:A26))` | `sum(v<st.mean(salary) for v in salary)` |

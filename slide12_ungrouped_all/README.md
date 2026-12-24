# Slide 12: Ungrouped data: all three

## Idea
Ungrouped data is raw values.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `marks` (column A of the Data sheet): 58, 34, 32, 47, 74, 67, 35, 34, 30, 39

## Tasks
1. ΣX
2. N
3. Mean
4. Median
5. Mode

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 450 | `=SUM(Data!A2:A11)` | `sum(marks)` |
| 2 | 10 | `=COUNT(Data!A2:A11)` | `len(marks)` |
| 3 | 45 | `=AVERAGE(Data!A2:A11)` | `st.mean(marks)` |
| 4 | 37 | `=MEDIAN(Data!A2:A11)` | `st.median(marks)` |
| 5 | 34 | `=MODE(Data!A2:A11)` | `st.mode(marks)` |

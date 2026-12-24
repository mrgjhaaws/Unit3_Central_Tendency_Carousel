# Slide 1: One number, the whole story

## Idea
Mean, median and mode can give three different answers for the same data.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `marks` (column A of the Data sheet): 58, 34, 32, 47, 74, 67, 35, 34, 30, 39

## Tasks
1. Mean of the marks
2. Median of the marks
3. Mode of the marks

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 45 | `=AVERAGE(Data!A2:A11)` | `st.mean(marks)` |
| 2 | 37 | `=MEDIAN(Data!A2:A11)` | `st.median(marks)` |
| 3 | 34 | `=MODE(Data!A2:A11)` | `st.mode(marks)` |

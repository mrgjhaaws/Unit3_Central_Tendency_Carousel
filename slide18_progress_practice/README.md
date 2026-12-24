# Slide 18: Check your progress

## Idea
Solve Q1 (raw data) and Q2 (grouped mean).

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `q1` (column A of the Data sheet): 23, 34, 43, 65, 67, 67, 78, 65, 43, 34, 45, 33, 23, 67, 60
- `f` (column B of the Data sheet): 4, 5, 6, 5, 5, 5
- `x` (column C of the Data sheet): 54.5, 44.5, 34.5, 24.5, 14.5, 5

## Tasks
1. Q1 mean
2. Q1 median
3. Q1 mode
4. Q2 grouped mean

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 49.8 | `=AVERAGE(Data!A2:A16)` | `st.mean(q1)` |
| 2 | 45 | `=MEDIAN(Data!A2:A16)` | `st.median(q1)` |
| 3 | 67 | `=MODE(Data!A2:A16)` | `st.mode(q1)` |
| 4 | 28.92 | `=SUMPRODUCT(Data!B2:B7,Data!C2:C7)/SUM(Data!B2:B7)` | `sum(a*b for a,b in zip(f,x))/sum(f)` |

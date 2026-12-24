# Slide 16: Grouped mode: method 1

## Idea
Mode = 3 × Median − 2 × Mean. Classes 50–59 down to 0–9.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `f` (column A of the Data sheet): 5, 7, 8, 10, 15, 5
- `x` (column B of the Data sheet): 54.5, 44.5, 34.5, 24.5, 14.5, 4.5

## Tasks
1. Grouped mean
2. Grouped median
3. Mode by method 1

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 26.9 | `=SUMPRODUCT(Data!A2:A7,Data!B2:B7)/SUM(Data!A2:A7)` | `sum(a*b for a,b in zip(f,x))/sum(f)` |
| 2 | 24.5 | `=19.5+(SUM(Data!A2:A7)/2-SUM(Data!A6:A7))/Data!A5*10` | `19.5+(sum(f)/2-sum(f[4:]))/f[3]*10` |
| 3 | 19.7 | `=3*(19.5+(SUM(Data!A2:A7)/2-SUM(Data!A6:A7))/Data!A5*10)-2*SUMPRODUCT(Data!A2:A7,Data!B2:B7)/SUM(Data!A2:A7)` | `3*(19.5+(sum(f)/2-sum(f[4:]))/f[3]*10)-2*sum(a*b for a,b in zip(f,x))/sum(f)` |

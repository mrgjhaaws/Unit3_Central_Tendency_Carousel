# Slide 13: Grouped data: mean

## Idea
M = ΣfX / N, where X is the class midpoint.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `f` (column A of the Data sheet): 5, 7, 5, 6, 4, 3
- `x` (column B of the Data sheet): 37, 32, 27, 22, 17, 12

## Tasks
1. N (total frequency)
2. ΣfX
3. Grouped mean

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 30 | `=SUM(Data!A2:A7)` | `sum(f)` |
| 2 | 780 | `=SUMPRODUCT(Data!A2:A7,Data!B2:B7)` | `sum(a*b for a,b in zip(f,x))` |
| 3 | 26 | `=SUMPRODUCT(Data!A2:A7,Data!B2:B7)/SUM(Data!A2:A7)` | `sum(a*b for a,b in zip(f,x))/sum(f)` |

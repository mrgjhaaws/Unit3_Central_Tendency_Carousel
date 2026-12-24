# Slide 20: Unit end Q5: 60 students

## Idea
Classes 50–59 down to 1–9. Median class 30–39, modal class 50–59.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `f` (column A of the Data sheet): 12, 10, 9, 11, 8, 10
- `x` (column B of the Data sheet): 54.5, 44.5, 34.5, 24.5, 14.5, 5

## Tasks
1. Grouped mean
2. Median
3. Mode by method 2

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 30.75 | `=SUMPRODUCT(Data!A2:A7,Data!B2:B7)/SUM(Data!A2:A7)` | `sum(a*b for a,b in zip(f,x))/sum(f)` |
| 2 | 30.61 | `=29.5+(SUM(Data!A2:A7)/2-SUM(Data!A5:A7))/Data!A4*10` | `29.5+(sum(f)/2-sum(f[3:]))/f[2]*10` |
| 3 | 50.93 | `=49.5+(Data!A2-Data!A3)/((Data!A2-Data!A3)+Data!A2)*10` | `49.5+(f[0]-f[1])/((f[0]-f[1])+f[0])*10` |

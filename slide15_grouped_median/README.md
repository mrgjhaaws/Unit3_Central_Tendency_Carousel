# Slide 15: Grouped data: median

## Idea
Md = L + [(N/2 − F)/fm] × i. Classes run 35–39 (top) down to 10–14.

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
1. N/2
2. L, the real lower limit of class 25–29
3. F, frequencies below the median class
4. Median

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 15 | `=SUM(Data!A2:A7)/2` | `sum(f)/2` |
| 2 | 24.5 | type the value | `24.5` |
| 3 | 13 | `=SUM(Data!A5:A7)` | `sum(f[3:])` |
| 4 | 26.5 | `=24.5+(SUM(Data!A2:A7)/2-SUM(Data!A5:A7))/Data!A4*5` | `24.5+(sum(f)/2-sum(f[3:]))/f[2]*5` |

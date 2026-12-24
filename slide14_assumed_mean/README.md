# Slide 14: Shortcut: assumed mean

## Idea
M = AM + (Σfx′/N) × i. Use AM = 22 and i = 5.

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
1. Σfx′
2. Mean by shortcut
3. Mean when AM = 27 instead

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 24 | `=SUMPRODUCT(Data!A2:A7,(Data!B2:B7-22)/5)` | `sum(a*(b-22)/5 for a,b in zip(f,x))` |
| 2 | 26 | `=22+SUMPRODUCT(Data!A2:A7,(Data!B2:B7-22)/5)/SUM(Data!A2:A7)*5` | `22+sum(a*(b-22)/5 for a,b in zip(f,x))/sum(f)*5` |
| 3 | 26 | `=27+SUMPRODUCT(Data!A2:A7,(Data!B2:B7-27)/5)/SUM(Data!A2:A7)*5` | `27+sum(a*(b-27)/5 for a,b in zip(f,x))/sum(f)*5` |

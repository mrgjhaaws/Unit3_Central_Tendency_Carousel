# Slide 28: Quiz: can you score 5/5?

## Idea
Work these out before opening the solution.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `q1` (column A of the Data sheet): 7, 2, 9, 4
- `q4` (column B of the Data sheet): 3, 5, 7, 9

## Tasks
1. Q1: median of 7, 2, 9, 4
2. Q2: measure for blood group
3. Q3: new mean (10 salaries, mean 50000, one rises 10000)
4. Q4: mode of 3,5,7,9 (write: No mode)
5. Q5: measure for house prices with a few mansions

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 5.5 | `=MEDIAN(Data!A2:A5)` | `st.median(q1)` |
| 2 | Mode | type the value | `'Mode'` |
| 3 | 51000 | `=(50000*10+10000)/10` | `(50000*10+10000)/10` |
| 4 | No mode | `=IFERROR(MODE(Data!B2:B5),"No mode")` | `"No mode" if max(q4.count(v) for v in q4)==1 else st.mode(q4)` |
| 5 | Median | type the value | `'Median'` |

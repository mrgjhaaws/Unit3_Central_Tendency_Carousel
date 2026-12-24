# Slide 29: Final mixed challenge

## Idea
Apply everything to one new data set of delivery times in minutes.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `minutes` (column A of the Data sheet): 25, 30, 28, 30, 35, 27, 30, 90, 26, 29

## Tasks
1. Mean
2. Median
3. Mode
4. Which should a delivery app quote as typical? (Mean/Median)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 35 | `=AVERAGE(Data!A2:A11)` | `st.mean(minutes)` |
| 2 | 29.5 | `=MEDIAN(Data!A2:A11)` | `st.median(minutes)` |
| 3 | 30 | `=MODE(Data!A2:A11)` | `st.mode(minutes)` |
| 4 | Median | type the value | `'Median'` |

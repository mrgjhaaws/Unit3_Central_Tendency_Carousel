# Slide 8: Which one should I use?

## Idea
Nominal: mode. Ordinal: median or mode. Skewed data: median.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `skewed` (column A of the Data sheet): 22, 25, 27, 28, 300

## Tasks
1. Mean
2. Median
3. Best measure for product names? (Mean/Median/Mode)
4. Best measure for this skewed data?

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 80.4 | `=AVERAGE(Data!A2:A6)` | `st.mean(skewed)` |
| 2 | 27 | `=MEDIAN(Data!A2:A6)` | `st.median(skewed)` |
| 3 | Mode | type the value | `'Mode'` |
| 4 | Median | type the value | `'Median'` |

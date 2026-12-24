# Slide 10: Median: pros and cons

## Idea
The median resists outliers but ignores the size of most values.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `before` (column A of the Data sheet): 40, 45, 50, 55, 60
- `after` (column B of the Data sheet): 40, 45, 50, 55, 160

## Tasks
1. Median before
2. Median after
3. Change in the median
4. Must data be sorted to find the median by hand? (Yes/No)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 50 | `=MEDIAN(Data!A2:A6)` | `st.median(before)` |
| 2 | 50 | `=MEDIAN(Data!B2:B6)` | `st.median(after)` |
| 3 | 0 | `=MEDIAN(Data!B2:B6)-MEDIAN(Data!A2:A6)` | `st.median(after)-st.median(before)` |
| 4 | Yes | type the value | `'Yes'` |

# Slide 9: Mean: pros and cons

## Idea
The mean uses every score, so one extreme value or a missing value matters.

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
1. Mean before
2. Mean after one value becomes 160
3. Change in the mean
4. Can the mean be computed with an open-ended class? (Yes/No)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 50 | `=AVERAGE(Data!A2:A6)` | `st.mean(before)` |
| 2 | 70 | `=AVERAGE(Data!B2:B6)` | `st.mean(after)` |
| 3 | 20 | `=AVERAGE(Data!B2:B6)-AVERAGE(Data!A2:A6)` | `st.mean(after)-st.mean(before)` |
| 4 | No | type the value | `'No'` |

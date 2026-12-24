# Slide 6: Median: the middle one

## Idea
Sort first. Odd count: take the middle. Even count: average the two middle values.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `odd` (column A of the Data sheet): 58, 34, 32, 47, 74, 67, 35, 34, 30
- `even` (column B of the Data sheet): 58, 34, 32, 47, 74, 67, 35, 34, 30, 39

## Tasks
1. Number of values in the odd data
2. Median of the odd data
3. Median of the even data
4. 5th smallest value of the even data

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 9 | `=COUNT(Data!A2:A10)` | `len(odd)` |
| 2 | 35 | `=MEDIAN(Data!A2:A10)` | `st.median(odd)` |
| 3 | 37 | `=MEDIAN(Data!B2:B11)` | `st.median(even)` |
| 4 | 35 | `=SMALL(Data!B2:B11,5)` | `sorted(even)[4]` |

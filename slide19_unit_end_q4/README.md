# Slide 19: Unit end Q4: 25 scores

## Idea
Compute all three measures.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `scores` (column A of the Data sheet): 44, 32, 34, 34, 45, 54, 56, 54, 55, 58, 45, 56, 54, 55, 56, 67, 79, 77, 88, 66, 89, 65, 43, 45, 54

## Tasks
1. Sum
2. Mean
3. Median
4. Mode
5. Times the mode appears

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 1405 | `=SUM(Data!A2:A26)` | `sum(scores)` |
| 2 | 56.2 | `=AVERAGE(Data!A2:A26)` | `st.mean(scores)` |
| 3 | 55 | `=MEDIAN(Data!A2:A26)` | `st.median(scores)` |
| 4 | 54 | `=MODE(Data!A2:A26)` | `st.mode(scores)` |
| 5 | 4 | `=COUNTIF(Data!A2:A26,MODE(Data!A2:A26))` | `scores.count(st.mode(scores))` |

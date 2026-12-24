# Slide 5: Mean: the balance point

## Idea
Mean = sum / count. Deviations from the mean add up to zero.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `scores` (column A of the Data sheet): 5, 4, 6, 3, 2
- `more` (column B of the Data sheet): 5, 4, 6, 3, 2, 8

## Tasks
1. Sum of scores
2. Mean of scores
3. Mean after adding the score 8
4. Sum of deviations from the mean (scores)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 20 | `=SUM(Data!A2:A6)` | `sum(scores)` |
| 2 | 4 | `=AVERAGE(Data!A2:A6)` | `st.mean(scores)` |
| 3 | 4.67 | `=AVERAGE(Data!B2:B7)` | `st.mean(more)` |
| 4 | 0 | `=SUMPRODUCT(Data!A2:A6-AVERAGE(Data!A2:A6))` | `sum(v-st.mean(scores) for v in scores)` |

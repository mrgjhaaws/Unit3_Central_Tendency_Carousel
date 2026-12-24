# Slide 4: 7 signs of a good measure

## Idea
A good measure is stable and not distorted by outliers.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `clean` (column A of the Data sheet): 20, 22, 23, 24, 26
- `outlier` (column B of the Data sheet): 20, 22, 23, 24, 226

## Tasks
1. Mean without the outlier
2. Mean with the outlier
3. Median with the outlier
4. Which measure changed less? (Mean/Median)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 23 | `=AVERAGE(Data!A2:A6)` | `st.mean(clean)` |
| 2 | 63 | `=AVERAGE(Data!B2:B6)` | `st.mean(outlier)` |
| 3 | 23 | `=MEDIAN(Data!B2:B6)` | `st.median(outlier)` |
| 4 | Median | type the value | `"Median"` |

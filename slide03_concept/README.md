# Slide 3: What is central tendency?

## Idea
One value near the centre summarises the whole data and allows comparison.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `girls` (column A of the Data sheet): 72, 65, 80, 77, 69, 85
- `boys` (column B of the Data sheet): 70, 62, 75, 81, 58, 74

## Tasks
1. Girls' mean
2. Boys' mean
3. Which group has the higher mean? (Girls/Boys)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 74.67 | `=AVERAGE(Data!A2:A7)` | `st.mean(girls)` |
| 2 | 70 | `=AVERAGE(Data!B2:B7)` | `st.mean(boys)` |
| 3 | Girls | `=IF(AVERAGE(Data!A2:A7)>AVERAGE(Data!B2:B7),"Girls","Boys")` | `"Girls" if st.mean(girls)>st.mean(boys) else "Boys"` |

# Slide 26: Excel and Python cheat sheet

## Idea
Practise each function once.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `rng` (column A of the Data sheet): 12, 15, 11, 15, 18, 20, 15, 12
- `f` (column B of the Data sheet): 2, 3, 5
- `x` (column C of the Data sheet): 10, 20, 30

## Tasks
1. =AVERAGE
2. =MEDIAN
3. =MODE
4. COUNTIF of 12
5. Grouped mean

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 14.75 | `=AVERAGE(Data!A2:A9)` | `st.mean(rng)` |
| 2 | 15 | `=MEDIAN(Data!A2:A9)` | `st.median(rng)` |
| 3 | 15 | `=MODE(Data!A2:A9)` | `st.mode(rng)` |
| 4 | 2 | `=COUNTIF(Data!A2:A9,12)` | `rng.count(12)` |
| 5 | 23 | `=SUMPRODUCT(Data!B2:B4,Data!C2:C4)/SUM(Data!B2:B4)` | `sum(a*b for a,b in zip(f,x))/sum(f)` |

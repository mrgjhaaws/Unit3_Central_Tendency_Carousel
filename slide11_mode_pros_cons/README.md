# Slide 11: Mode: pros and cons

## Idea
The mode works on categories. Excel MODE needs numbers, so count text with COUNTIF.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `size` (column A of the Data sheet): M, L, M, S, M, XL, L, M, S

## Tasks
1. How many times does M appear?
2. How many times does L appear?
3. Modal size

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 4 | `=COUNTIF(Data!A2:A10,"M")` | `size.count("M")` |
| 2 | 2 | `=COUNTIF(Data!A2:A10,"L")` | `size.count("L")` |
| 3 | M | type the value | `st.mode(size)` |

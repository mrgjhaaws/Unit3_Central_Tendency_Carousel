# Slide 7: Mode: the most frequent

## Idea
Data can have one mode, several modes or none.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `uni` (column A of the Data sheet): 2, 3, 3, 5
- `bi` (column B of the Data sheet): 2, 2, 5, 5, 7
- `nomode` (column C of the Data sheet): 2, 4, 6, 8

## Tasks
1. Mode of the unimodal data
2. How many modes does the bimodal data have?
3. Larger of the two modes
4. Mode of 2,4,6,8 (write: No mode)

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 3 | `=MODE(Data!A2:A5)` | `st.mode(uni)` |
| 2 | 2 | type the value | `len(st.multimode(bi))` |
| 3 | 5 | type the value | `max(st.multimode(bi))` |
| 4 | No mode | `=IFERROR(MODE(Data!C2:C5),"No mode")` | `"No mode" if max(nomode.count(v) for v in nomode)==1 else st.mode(nomode)` |

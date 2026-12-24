# Slide 17: Grouped mode: method 2

## Idea
Mo = L + [d1/(d1+d2)] × i. Modal class 30–34, L = 29.5, i = 5.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `f` (column A of the Data sheet): 5, 7, 5, 6, 4, 3
- `x` (column B of the Data sheet): 37, 32, 27, 22, 17, 12

## Tasks
1. fm, highest frequency
2. d1 (modal minus class below)
3. d2 (modal minus class above)
4. Mode

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 7 | `=MAX(Data!A2:A7)` | `max(f)` |
| 2 | 2 | `=Data!A3-Data!A4` | `f[1]-f[2]` |
| 3 | 2 | `=Data!A3-Data!A2` | `f[1]-f[0]` |
| 4 | 32 | `=29.5+(Data!A3-Data!A4)/((Data!A3-Data!A4)+(Data!A3-Data!A2))*5` | `29.5+(f[1]-f[2])/((f[1]-f[2])+(f[1]-f[0]))*5` |

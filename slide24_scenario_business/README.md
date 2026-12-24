# Slide 24: Scenario 3: daily sales

## Idea
30 days, practice data.

## Files
| File | Use |
|---|---|
| `practice.xlsx` | Type answers in the yellow cells on the **Practice** sheet; column C checks them |
| `practice.py` | Fill in `my_answers`, then run `python practice.py` |
| `solution.py` | Worked answers in Python |

## Data
- `sales` (column A of the Data sheet): 21800, 25600, 27000, 23500, 20100, 20500, 24000, 26000, 21400, 27800, 28500, 22500, 45000, 22000, 24200, 22300, 24500, 23000, 23800, 62000, 26500, 19200, 21000, 25200, 78000, 25000, 23200, 18500, 22800, 24800
- `product` (column B of the Data sheet): Pen, Bottle, Calculator, Pen, Pen, Pen, Bag, Notebook, Notebook, Notebook, Bottle, Bag, Calculator, Bag, Bottle, Notebook, Pen, Calculator, Notebook, Bag, Notebook, Notebook, Pen, Notebook, Notebook, Bag, Pen, Calculator, Notebook, Notebook

## Tasks
1. Mean daily sales
2. Median daily sales
3. Days Notebook was the top product
4. Days with sales above 40,000

## Steps
1. Try each task by hand.
2. Check it in `practice.xlsx`.
3. Repeat it in `practice.py`.

## Answers (try first)
| # | Answer | Excel | Python |
|---|---|---|---|
| 1 | 27323.33 | `=AVERAGE(Data!A2:A31)` | `st.mean(sales)` |
| 2 | 23900 | `=MEDIAN(Data!A2:A31)` | `st.median(sales)` |
| 3 | 11 | `=COUNTIF(Data!B2:B31,"Notebook")` | `product.count("Notebook")` |
| 4 | 3 | `=COUNTIF(Data!A2:A31,">40000")` | `sum(v>40000 for v in sales)` |

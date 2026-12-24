import statistics as st

from solution import ANSWERS

# Data for this slide
sales = [21800, 25600, 27000, 23500, 20100, 20500, 24000, 26000, 21400, 27800, 28500, 22500, 45000, 22000, 24200, 22300, 24500, 23000, 23800, 62000, 26500, 19200, 21000, 25200, 78000, 25000, 23200, 18500, 22800, 24800]
product = ['Pen', 'Bottle', 'Calculator', 'Pen', 'Pen', 'Pen', 'Bag', 'Notebook', 'Notebook', 'Notebook', 'Bottle', 'Bag', 'Calculator', 'Bag', 'Bottle', 'Notebook', 'Pen', 'Calculator', 'Notebook', 'Bag', 'Notebook', 'Notebook', 'Pen', 'Notebook', 'Notebook', 'Bag', 'Pen', 'Calculator', 'Notebook', 'Notebook']

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Mean daily sales
    None,  # 2. Median daily sales
    None,  # 3. Days Notebook was the top product
    None,  # 4. Days with sales above 40,000
]


def is_correct(mine, right):
    if isinstance(right, str):
        return str(mine).strip().lower() == right.lower()
    return isinstance(mine, (int, float)) and abs(mine - right) < 0.01


score = 0
for number, (mine, (question, right)) in enumerate(zip(my_answers, ANSWERS), 1):
    if mine is None:
        print(f"{number}. {question}: not answered")
    elif is_correct(mine, right):
        score += 1
        print(f"{number}. {question}: correct")
    else:
        print(f"{number}. {question}: try again")
print(f"Score: {score} / {len(ANSWERS)}")

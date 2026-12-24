import statistics as st

from solution import ANSWERS

# Data for this slide
skewed = [22, 25, 27, 28, 300]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Mean
    None,  # 2. Median
    None,  # 3. Best measure for product names? (Mean/Median/Mode)
    None,  # 4. Best measure for this skewed data?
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

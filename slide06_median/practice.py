import statistics as st

from solution import ANSWERS

# Data for this slide
odd = [58, 34, 32, 47, 74, 67, 35, 34, 30]
even = [58, 34, 32, 47, 74, 67, 35, 34, 30, 39]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Number of values in the odd data
    None,  # 2. Median of the odd data
    None,  # 3. Median of the even data
    None,  # 4. 5th smallest value of the even data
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

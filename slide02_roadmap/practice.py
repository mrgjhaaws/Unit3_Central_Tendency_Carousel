import statistics as st

from solution import ANSWERS

# Data for this slide
measure = ['Mean', 'Median', 'Mode']
grouped_methods = [1, 1, 2]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. How many measures of central tendency does the unit cover?
    None,  # 2. How many methods are taught for grouped mode?
    None,  # 3. How many methods are taught for grouped mean (direct and shortcut)?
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

import statistics as st

from solution import ANSWERS

# Data for this slide
q1 = [23, 34, 43, 65, 67, 67, 78, 65, 43, 34, 45, 33, 23, 67, 60]
f = [4, 5, 6, 5, 5, 5]
x = [54.5, 44.5, 34.5, 24.5, 14.5, 5]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Q1 mean
    None,  # 2. Q1 median
    None,  # 3. Q1 mode
    None,  # 4. Q2 grouped mean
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

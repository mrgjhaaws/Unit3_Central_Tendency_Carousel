import statistics as st

from solution import ANSWERS

# Data for this slide
rng = [12, 15, 11, 15, 18, 20, 15, 12]
f = [2, 3, 5]
x = [10, 20, 30]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. =AVERAGE
    None,  # 2. =MEDIAN
    None,  # 3. =MODE
    None,  # 4. COUNTIF of 12
    None,  # 5. Grouped mean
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

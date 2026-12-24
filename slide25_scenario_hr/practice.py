import statistics as st

from solution import ANSWERS

# Data for this slide
salary = [35000, 38000, 65000, 48000, 42000, 30000, 32000, 28000, 90000, 180000, 25000, 40000, 22000, 24000, 32000, 30000, 30000, 250000, 45000, 30000, 55000, 30000, 25000, 28000, 35000]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Mean salary
    None,  # 2. Median salary
    None,  # 3. Mode salary
    None,  # 4. Employees earning less than the mean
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

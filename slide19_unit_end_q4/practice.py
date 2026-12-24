import statistics as st

from solution import ANSWERS

# Data for this slide
scores = [44, 32, 34, 34, 45, 54, 56, 54, 55, 58, 45, 56, 54, 55, 56, 67, 79, 77, 88, 66, 89, 65, 43, 45, 54]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Sum
    None,  # 2. Mean
    None,  # 3. Median
    None,  # 4. Mode
    None,  # 5. Times the mode appears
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

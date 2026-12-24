import statistics as st

from solution import ANSWERS

# Data for this slide
example = [1, 2, 3]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Measure for normally distributed data
    None,  # 2. Measure for skewed data
    None,  # 3. Measure for categories
    None,  # 4. Name for an extreme value
    None,  # 5. Name for data arranged in a frequency distribution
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

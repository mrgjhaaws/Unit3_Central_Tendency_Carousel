import statistics as st

from solution import ANSWERS

# Data for this slide
girls = [72, 65, 80, 77, 69, 85]
boys = [70, 62, 75, 81, 58, 74]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Girls' mean
    None,  # 2. Boys' mean
    None,  # 3. Which group has the higher mean? (Girls/Boys)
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

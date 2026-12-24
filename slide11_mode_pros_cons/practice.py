import statistics as st

from solution import ANSWERS

# Data for this slide
size = ['M', 'L', 'M', 'S', 'M', 'XL', 'L', 'M', 'S']

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. How many times does M appear?
    None,  # 2. How many times does L appear?
    None,  # 3. Modal size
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

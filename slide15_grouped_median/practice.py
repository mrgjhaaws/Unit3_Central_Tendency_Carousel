import statistics as st

from solution import ANSWERS

# Data for this slide
f = [5, 7, 5, 6, 4, 3]
x = [37, 32, 27, 22, 17, 12]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. N/2
    None,  # 2. L, the real lower limit of class 25–29
    None,  # 3. F, frequencies below the median class
    None,  # 4. Median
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

import statistics as st

from solution import ANSWERS

# Data for this slide
f = [5, 7, 5, 6, 4, 3]
x = [37, 32, 27, 22, 17, 12]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. fm, highest frequency
    None,  # 2. d1 (modal minus class below)
    None,  # 3. d2 (modal minus class above)
    None,  # 4. Mode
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

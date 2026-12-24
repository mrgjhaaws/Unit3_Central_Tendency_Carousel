import statistics as st

from solution import ANSWERS

# Data for this slide
q1 = [7, 2, 9, 4]
q4 = [3, 5, 7, 9]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Q1: median of 7, 2, 9, 4
    None,  # 2. Q2: measure for blood group
    None,  # 3. Q3: new mean (10 salaries, mean 50000, one rises 10000)
    None,  # 4. Q4: mode of 3,5,7,9 (write: No mode)
    None,  # 5. Q5: measure for house prices with a few mansions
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

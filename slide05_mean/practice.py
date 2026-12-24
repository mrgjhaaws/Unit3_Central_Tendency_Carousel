import statistics as st

from solution import ANSWERS

# Data for this slide
scores = [5, 4, 6, 3, 2]
more = [5, 4, 6, 3, 2, 8]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Sum of scores
    None,  # 2. Mean of scores
    None,  # 3. Mean after adding the score 8
    None,  # 4. Sum of deviations from the mean (scores)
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

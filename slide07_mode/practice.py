import statistics as st

from solution import ANSWERS

# Data for this slide
uni = [2, 3, 3, 5]
bi = [2, 2, 5, 5, 7]
nomode = [2, 4, 6, 8]

# Replace each None with your own code or value, then run: python practice.py
my_answers = [
    None,  # 1. Mode of the unimodal data
    None,  # 2. How many modes does the bimodal data have?
    None,  # 3. Larger of the two modes
    None,  # 4. Mode of 2,4,6,8 (write: No mode)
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

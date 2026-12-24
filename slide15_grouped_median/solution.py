import statistics as st

f = [5, 7, 5, 6, 4, 3]
x = [37, 32, 27, 22, 17, 12]

ANSWERS = [
    ('N/2',
     sum(f)/2),
    ('L, the real lower limit of class 25–29',
     24.5),
    ('F, frequencies below the median class',
     sum(f[3:])),
    ('Median',
     24.5+(sum(f)/2-sum(f[3:]))/f[2]*5),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

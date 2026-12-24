import statistics as st

f = [5, 7, 5, 6, 4, 3]
x = [37, 32, 27, 22, 17, 12]

ANSWERS = [
    ('N (total frequency)',
     sum(f)),
    ('ΣfX',
     sum(a*b for a,b in zip(f,x))),
    ('Grouped mean',
     sum(a*b for a,b in zip(f,x))/sum(f)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

import statistics as st

f = [5, 7, 8, 10, 15, 5]
x = [54.5, 44.5, 34.5, 24.5, 14.5, 4.5]

ANSWERS = [
    ('Grouped mean',
     sum(a*b for a,b in zip(f,x))/sum(f)),
    ('Grouped median',
     19.5+(sum(f)/2-sum(f[4:]))/f[3]*10),
    ('Mode by method 1',
     3*(19.5+(sum(f)/2-sum(f[4:]))/f[3]*10)-2*sum(a*b for a,b in zip(f,x))/sum(f)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

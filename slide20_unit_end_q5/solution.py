import statistics as st

f = [12, 10, 9, 11, 8, 10]
x = [54.5, 44.5, 34.5, 24.5, 14.5, 5]

ANSWERS = [
    ('Grouped mean',
     sum(a*b for a,b in zip(f,x))/sum(f)),
    ('Median',
     29.5+(sum(f)/2-sum(f[3:]))/f[2]*10),
    ('Mode by method 2',
     49.5+(f[0]-f[1])/((f[0]-f[1])+f[0])*10),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

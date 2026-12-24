import statistics as st

f = [5, 7, 5, 6, 4, 3]
x = [37, 32, 27, 22, 17, 12]

ANSWERS = [
    ('Σfx′',
     sum(a*(b-22)/5 for a,b in zip(f,x))),
    ('Mean by shortcut',
     22+sum(a*(b-22)/5 for a,b in zip(f,x))/sum(f)*5),
    ('Mean when AM = 27 instead',
     27+sum(a*(b-27)/5 for a,b in zip(f,x))/sum(f)*5),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

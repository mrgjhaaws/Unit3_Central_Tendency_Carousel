import statistics as st

f = [5, 7, 5, 6, 4, 3]
x = [37, 32, 27, 22, 17, 12]

ANSWERS = [
    ('fm, highest frequency',
     max(f)),
    ('d1 (modal minus class below)',
     f[1]-f[2]),
    ('d2 (modal minus class above)',
     f[1]-f[0]),
    ('Mode',
     29.5+(f[1]-f[2])/((f[1]-f[2])+(f[1]-f[0]))*5),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

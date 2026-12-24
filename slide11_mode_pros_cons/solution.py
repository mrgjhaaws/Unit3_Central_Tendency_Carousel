import statistics as st

size = ['M', 'L', 'M', 'S', 'M', 'XL', 'L', 'M', 'S']

ANSWERS = [
    ('How many times does M appear?',
     size.count("M")),
    ('How many times does L appear?',
     size.count("L")),
    ('Modal size',
     st.mode(size)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

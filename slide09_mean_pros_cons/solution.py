import statistics as st

before = [40, 45, 50, 55, 60]
after = [40, 45, 50, 55, 160]

ANSWERS = [
    ('Mean before',
     st.mean(before)),
    ('Mean after one value becomes 160',
     st.mean(after)),
    ('Change in the mean',
     st.mean(after)-st.mean(before)),
    ('Can the mean be computed with an open-ended class? (Yes/No)',
     'No'),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

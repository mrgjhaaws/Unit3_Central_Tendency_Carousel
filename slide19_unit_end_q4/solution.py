import statistics as st

scores = [44, 32, 34, 34, 45, 54, 56, 54, 55, 58, 45, 56, 54, 55, 56, 67, 79, 77, 88, 66, 89, 65, 43, 45, 54]

ANSWERS = [
    ('Sum',
     sum(scores)),
    ('Mean',
     st.mean(scores)),
    ('Median',
     st.median(scores)),
    ('Mode',
     st.mode(scores)),
    ('Times the mode appears',
     scores.count(st.mode(scores))),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

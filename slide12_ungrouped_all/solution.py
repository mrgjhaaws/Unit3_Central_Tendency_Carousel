import statistics as st

marks = [58, 34, 32, 47, 74, 67, 35, 34, 30, 39]

ANSWERS = [
    ('ΣX',
     sum(marks)),
    ('N',
     len(marks)),
    ('Mean',
     st.mean(marks)),
    ('Median',
     st.median(marks)),
    ('Mode',
     st.mode(marks)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

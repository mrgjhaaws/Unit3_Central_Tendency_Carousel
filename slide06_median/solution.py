import statistics as st

odd = [58, 34, 32, 47, 74, 67, 35, 34, 30]
even = [58, 34, 32, 47, 74, 67, 35, 34, 30, 39]

ANSWERS = [
    ('Number of values in the odd data',
     len(odd)),
    ('Median of the odd data',
     st.median(odd)),
    ('Median of the even data',
     st.median(even)),
    ('5th smallest value of the even data',
     sorted(even)[4]),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

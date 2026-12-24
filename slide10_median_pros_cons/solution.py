import statistics as st

before = [40, 45, 50, 55, 60]
after = [40, 45, 50, 55, 160]

ANSWERS = [
    ('Median before',
     st.median(before)),
    ('Median after',
     st.median(after)),
    ('Change in the median',
     st.median(after)-st.median(before)),
    ('Must data be sorted to find the median by hand? (Yes/No)',
     'Yes'),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

import statistics as st

skewed = [22, 25, 27, 28, 300]

ANSWERS = [
    ('Mean',
     st.mean(skewed)),
    ('Median',
     st.median(skewed)),
    ('Best measure for product names? (Mean/Median/Mode)',
     'Mode'),
    ('Best measure for this skewed data?',
     'Median'),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

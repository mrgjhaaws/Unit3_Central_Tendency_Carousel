import statistics as st

minutes = [25, 30, 28, 30, 35, 27, 30, 90, 26, 29]

ANSWERS = [
    ('Mean',
     st.mean(minutes)),
    ('Median',
     st.median(minutes)),
    ('Mode',
     st.mode(minutes)),
    ('Which should a delivery app quote as typical? (Mean/Median)',
     'Median'),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

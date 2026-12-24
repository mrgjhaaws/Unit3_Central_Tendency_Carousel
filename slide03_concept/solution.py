import statistics as st

girls = [72, 65, 80, 77, 69, 85]
boys = [70, 62, 75, 81, 58, 74]

ANSWERS = [
    ("Girls' mean",
     st.mean(girls)),
    ("Boys' mean",
     st.mean(boys)),
    ('Which group has the higher mean? (Girls/Boys)',
     "Girls" if st.mean(girls)>st.mean(boys) else "Boys"),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

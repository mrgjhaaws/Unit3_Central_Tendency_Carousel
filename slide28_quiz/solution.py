import statistics as st

q1 = [7, 2, 9, 4]
q4 = [3, 5, 7, 9]

ANSWERS = [
    ('Q1: median of 7, 2, 9, 4',
     st.median(q1)),
    ('Q2: measure for blood group',
     'Mode'),
    ('Q3: new mean (10 salaries, mean 50000, one rises 10000)',
     (50000*10+10000)/10),
    ('Q4: mode of 3,5,7,9 (write: No mode)',
     "No mode" if max(q4.count(v) for v in q4)==1 else st.mode(q4)),
    ('Q5: measure for house prices with a few mansions',
     'Median'),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

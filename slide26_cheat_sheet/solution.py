import statistics as st

rng = [12, 15, 11, 15, 18, 20, 15, 12]
f = [2, 3, 5]
x = [10, 20, 30]

ANSWERS = [
    ('=AVERAGE',
     st.mean(rng)),
    ('=MEDIAN',
     st.median(rng)),
    ('=MODE',
     st.mode(rng)),
    ('COUNTIF of 12',
     rng.count(12)),
    ('Grouped mean',
     sum(a*b for a,b in zip(f,x))/sum(f)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

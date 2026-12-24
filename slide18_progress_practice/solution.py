import statistics as st

q1 = [23, 34, 43, 65, 67, 67, 78, 65, 43, 34, 45, 33, 23, 67, 60]
f = [4, 5, 6, 5, 5, 5]
x = [54.5, 44.5, 34.5, 24.5, 14.5, 5]

ANSWERS = [
    ('Q1 mean',
     st.mean(q1)),
    ('Q1 median',
     st.median(q1)),
    ('Q1 mode',
     st.mode(q1)),
    ('Q2 grouped mean',
     sum(a*b for a,b in zip(f,x))/sum(f)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

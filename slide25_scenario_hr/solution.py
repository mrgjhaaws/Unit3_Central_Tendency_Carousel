import statistics as st

salary = [35000, 38000, 65000, 48000, 42000, 30000, 32000, 28000, 90000, 180000, 25000, 40000, 22000, 24000, 32000, 30000, 30000, 250000, 45000, 30000, 55000, 30000, 25000, 28000, 35000]

ANSWERS = [
    ('Mean salary',
     st.mean(salary)),
    ('Median salary',
     st.median(salary)),
    ('Mode salary',
     st.mode(salary)),
    ('Employees earning less than the mean',
     sum(v<st.mean(salary) for v in salary)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

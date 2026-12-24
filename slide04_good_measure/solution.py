import statistics as st

clean = [20, 22, 23, 24, 26]
outlier = [20, 22, 23, 24, 226]

ANSWERS = [
    ('Mean without the outlier',
     st.mean(clean)),
    ('Mean with the outlier',
     st.mean(outlier)),
    ('Median with the outlier',
     st.median(outlier)),
    ('Which measure changed less? (Mean/Median)',
     "Median"),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

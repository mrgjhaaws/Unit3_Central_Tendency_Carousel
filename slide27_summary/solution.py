import statistics as st

example = [1, 2, 3]

ANSWERS = [
    ('Measure for normally distributed data',
     'Mean'),
    ('Measure for skewed data',
     'Median'),
    ('Measure for categories',
     'Mode'),
    ('Name for an extreme value',
     'Outlier'),
    ('Name for data arranged in a frequency distribution',
     'Grouped'),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

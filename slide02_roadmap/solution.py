import statistics as st

measure = ['Mean', 'Median', 'Mode']
grouped_methods = [1, 1, 2]

ANSWERS = [
    ('How many measures of central tendency does the unit cover?',
     3),
    ('How many methods are taught for grouped mode?',
     2),
    ('How many methods are taught for grouped mean (direct and shortcut)?',
     2),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

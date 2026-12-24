import statistics as st

scores = [5, 4, 6, 3, 2]
more = [5, 4, 6, 3, 2, 8]

ANSWERS = [
    ('Sum of scores',
     sum(scores)),
    ('Mean of scores',
     st.mean(scores)),
    ('Mean after adding the score 8',
     st.mean(more)),
    ('Sum of deviations from the mean (scores)',
     sum(v-st.mean(scores) for v in scores)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

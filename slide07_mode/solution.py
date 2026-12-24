import statistics as st

uni = [2, 3, 3, 5]
bi = [2, 2, 5, 5, 7]
nomode = [2, 4, 6, 8]

ANSWERS = [
    ('Mode of the unimodal data',
     st.mode(uni)),
    ('How many modes does the bimodal data have?',
     len(st.multimode(bi))),
    ('Larger of the two modes',
     max(st.multimode(bi))),
    ('Mode of 2,4,6,8 (write: No mode)',
     "No mode" if max(nomode.count(v) for v in nomode)==1 else st.mode(nomode)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

import statistics as st

sales = [21800, 25600, 27000, 23500, 20100, 20500, 24000, 26000, 21400, 27800, 28500, 22500, 45000, 22000, 24200, 22300, 24500, 23000, 23800, 62000, 26500, 19200, 21000, 25200, 78000, 25000, 23200, 18500, 22800, 24800]
product = ['Pen', 'Bottle', 'Calculator', 'Pen', 'Pen', 'Pen', 'Bag', 'Notebook', 'Notebook', 'Notebook', 'Bottle', 'Bag', 'Calculator', 'Bag', 'Bottle', 'Notebook', 'Pen', 'Calculator', 'Notebook', 'Bag', 'Notebook', 'Notebook', 'Pen', 'Notebook', 'Notebook', 'Bag', 'Pen', 'Calculator', 'Notebook', 'Notebook']

ANSWERS = [
    ('Mean daily sales',
     st.mean(sales)),
    ('Median daily sales',
     st.median(sales)),
    ('Days Notebook was the top product',
     product.count("Notebook")),
    ('Days with sales above 40,000',
     sum(v>40000 for v in sales)),
]

if __name__ == "__main__":
    for question, answer in ANSWERS:
        print(f"{question}: {round(answer, 2) if isinstance(answer, float) else answer}")

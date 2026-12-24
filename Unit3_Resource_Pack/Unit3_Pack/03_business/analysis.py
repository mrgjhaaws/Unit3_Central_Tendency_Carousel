from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "data.csv")

sales = df["Sales_INR"]
print("Mean daily sales  :", round(sales.mean(), 2))
print("Median daily sales:", sales.median())
print(df["Top_Product"].value_counts())
print("Most frequent top product:", df["Top_Product"].mode().tolist())

plt.hist(df["Sales_INR"], bins=10, edgecolor="white")
plt.axvline(df["Sales_INR"].mean(), color="red", label="Mean")
plt.axvline(df["Sales_INR"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Daily sales (INR)")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)

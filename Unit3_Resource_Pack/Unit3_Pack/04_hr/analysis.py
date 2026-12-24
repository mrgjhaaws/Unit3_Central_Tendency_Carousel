from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "data.csv")

salary = df["Monthly_Salary"]
print("Mean  :", round(salary.mean(), 2))
print("Median:", salary.median())
print("Mode  :", salary.mode().tolist())
print(salary.value_counts().head())
print("Below the mean:", int((salary < salary.mean()).sum()), "of", len(salary))

plt.hist(df["Monthly_Salary"], bins=10, edgecolor="white")
plt.axvline(df["Monthly_Salary"].mean(), color="red", label="Mean")
plt.axvline(df["Monthly_Salary"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Monthly salary (INR)")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)

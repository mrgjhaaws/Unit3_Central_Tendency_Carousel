from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "data.csv")

marks = df["Marks"]
print("Mean  :", round(marks.mean(), 2))
print("Median:", marks.median())
print("Mode  :", marks.mode().tolist())
print("Middle student(s):", df.loc[marks == marks.median(), "Student_ID"].tolist())

plt.hist(df["Marks"], bins=10, edgecolor="white")
plt.axvline(df["Marks"].mean(), color="red", label="Mean")
plt.axvline(df["Marks"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Marks")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).parent
df = pd.read_csv(HERE / "data.csv")

bins = [0, 18, 30, 45, 60, 200]
labels = ["0-17", "18-29", "30-44", "45-59", "60+"]
df["Age_Group"] = pd.cut(df["Age"], bins=bins, labels=labels, right=False)

print("Mean waiting  :", round(df["Waiting_Min"].mean(), 2))
print("Median waiting:", df["Waiting_Min"].median())
print("Median consult:", df["Consult_Min"].median())
print("Mode consult  :", df["Consult_Min"].mode().tolist())
print(df["Age_Group"].value_counts().reindex(labels))
print("Most frequent age group:", df["Age_Group"].mode().tolist())

plt.hist(df["Waiting_Min"], bins=10, edgecolor="white")
plt.axvline(df["Waiting_Min"].mean(), color="red", label="Mean")
plt.axvline(df["Waiting_Min"].median(), color="black", linestyle="--", label="Median")
plt.xlabel("Waiting time (minutes)")
plt.ylabel("Count")
plt.legend()
plt.savefig(HERE / "chart.png", dpi=150)

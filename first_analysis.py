import pandas as pd
import matplotlib.pyplot as plt

data = {
    "student": ["A", "B", "C", "D", "E"],
    "math_score": [80, 65, 90, 75, 88],
    "stats_score": [70, 72, 95, 78, 85],
}

df = pd.DataFrame(data)

print("Data:")
print(df)

print("\nBasic statistics:")
print(df.describe())

df["average_score"] = (df["math_score"] + df["stats_score"]) / 2

print("\nWith average score:")
print(df)

plt.bar(df["student"], df["average_score"])
plt.title("Average Score by Student")
plt.xlabel("Student")
plt.ylabel("Average Score")
plt.show()

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# Sample data containing normal values and a few abnormal outliers
values = [12, 15, 14, 16, 13, 14, 15, 14, 15, 13, 14, 90, 95, 11, 13, 14, 16, 13, 14, 200]

df = pd.DataFrame({"value": values})

# Calculate IQR and outlier bounds
q1 = df["value"].quantile(0.25)
q3 = df["value"].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = df[(df["value"] < lower_bound) | (df["value"] > upper_bound)]

print("Sample values:")
print(values)
print()
print(f"Q1: {q1}")
print(f"Q3: {q3}")
print(f"IQR: {iqr}")
print(f"Lower bound: {lower_bound}")
print(f"Upper bound: {upper_bound}")
print()
print("Detected outliers:")
print(outliers)

# Plot the box plot
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x="value", color="skyblue")
plt.title("Box Plot with Outlier Detection")
plt.xlabel("Value")

# Annotate the outliers on the plot
for i, row in outliers.iterrows():
    plt.text(row["value"], 0.02, str(row["value"]), horizontalalignment="center", color="red")

plt.tight_layout()
plt.show()
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# Sample temperature readings for 24 hours (in degrees Celsius)
temperatures = [15.2, 15.5, 15.3, 15.1, 14.9, 15.0, 15.4, 15.6,
                16.0, 17.2, 18.1, 19.3, 20.0, 20.5, 20.8, 21.1,
                22.0, 22.5, 22.2, 21.8, 21.0, 18.5, 16.9, 5.0]

hours = list(range(1, 25))

df = pd.DataFrame({"hour": hours, "temperature": temperatures})

# Detect outliers using the IQR method
q1 = df["temperature"].quantile(0.25)
q3 = df["temperature"].quantile(0.75)
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

outliers = df[(df["temperature"] < lower_bound) | (df["temperature"] > upper_bound)]

print("24-hour temperature readings:")
print(df.to_string(index=False))
print()
print(f"Q1: {q1:.2f}")
print(f"Q3: {q3:.2f}")
print(f"IQR: {iqr:.2f}")
print(f"Lower bound: {lower_bound:.2f}")
print(f"Upper bound: {upper_bound:.2f}")
print()
print("Detected outlier readings:")
print(outliers.to_string(index=False))

# Plot the temperature box plot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="temperature", color="skyblue")
plt.title("24-hour Temperature Box Plot")
plt.xlabel("Temperature (°C)")

# Annotate the outliers on the box plot
for _, row in outliers.iterrows():
    plt.text(row["temperature"], 0.02, f"{row['temperature']:.1f}°C (h{row['hour']})",
             horizontalalignment="center", color="red", fontsize=9)

plt.tight_layout()
plt.show()
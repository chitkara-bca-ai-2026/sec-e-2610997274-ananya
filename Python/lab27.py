import numpy as np

print("=" * 40)
print("       DATA ANALYSIS & VARIATION TOOL")
print("=" * 40)
n = int(input("How many values do you want to analyze? "))

values = []

for i in range(n):
    num = float(input(f"Enter value {i+1}: "))
    values.append(num)
data = np.array(values)
total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)

print("\n--- Dataset Summary ---")
print("Values Entered :", data)
print("Total Count    :", data.size)
print("Sum            :", round(total, 2))
print("Mean (Average) :", round(mean, 2))
print("Minimum        :", round(minimum, 2))
print("Maximum        :", round(maximum, 2))
variance = np.var(data)
std = np.std(data)

print("\n--- Spread & Variation Measures ---")
print("Variance (var) :", round(variance, 2))
print("Std Deviation  :", round(std, 2))

if std < 10:
    print("Spread Insight : Low variation (values stay close to the mean).")
else:
    print("Spread Insight : High variation (values are widely spread out).")

above_mean = data[data > mean]

print("\n--- Values Above Mean ---")
print("Above-Mean Values :", above_mean)
print("Count Above Mean  :", above_mean.size)

print("=" * 40)
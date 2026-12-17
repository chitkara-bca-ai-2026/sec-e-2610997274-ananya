import numpy as np

print("=" * 50)
print("       SCIENTIFIC DATA PROCESSING TOOL")
print("=" * 50)

n = int(input("How many readings do you want to enter? "))

values = []
for i in range(1, n + 1):
    values.append(float(input(f"Enter reading {i}: ")))

readings = np.array(values)
baseline = np.zeros(n)

print("\n--- Array Details ---")
print("Original Readings :", readings)
print("Dimensions (ndim) :", readings.ndim)
print("Shape             :", readings.shape)
print("Total Items (size):", readings.size)
print("Data Type (dtype) :", readings.dtype)
print("Baseline (Zeros)  :", baseline)

print("\n--- Adjust Readings ---")
offset = float(input("Enter adjustment value to add (e.g., 2.5): "))
factor = float(input("Enter multiplier value to scale (e.g., 1.5): "))

added = readings + offset
scaled = readings * factor

print("\n--- Adjusted Arrays ---")
print(f"After adding {offset}     :", added)
print(f"After multiplying by {factor}:", scaled)
print("=" * 50)
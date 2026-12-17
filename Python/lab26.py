import numpy as np

print("=" * 50)
print("          IMAGE DATA PROCESSING TOOL")
print("=" * 50)

image = np.arange(10, 170, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(image)
print("Shape     :", image.shape)
print("Dimensions:", image.ndim)

print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel  [0, 0]  :", image[0, 0])
print("Bottom-right    [-1, -1]:", image[-1, -1])

while True:
    row = int(input("Enter row index (0-3) to inspect   : "))
    col = int(input("Enter column index (0-3) to inspect: "))
    if 0 <= row <= 3 and 0 <= col <= 3:
        break
    print("[ERROR] Index out of bounds. Please enter values between 0 and 3.")
print(f"Pixel at ({row}, {col}) = {image[row, col]}")

print("\n--- 3. Slicing & Cropping ---")
while True:
    column = int(input("Enter column index (0-3) to extract full column: "))
    if 0 <= column <= 3:
        break
    print("[ERROR] Column index out of bounds. Please enter a value between 0 and 3.")
print(f"Column {column} pixels:", image[:, column])

crop = image[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:\n", crop)
brightness = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
brightened = crop + brightness
print("Brightened Crop:\n", brightened)
print("Original Image Top-Left [0, 0] Still Unchanged:", image[0, 0])

print("\n--- 4. Reshaping & Orientation ---")
print("Reshaped (2x8):\n", image.reshape(2, 8))
print("Transposed (.T):\n", image.T)
flat = image.flatten()
print("Flattened Back to 1D:", flat)
print("Flattened Shape     :", flat.shape)
print("=" * 50)
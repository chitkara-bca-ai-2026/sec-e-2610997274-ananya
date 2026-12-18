import pandas as pd

df = pd.read_csv("campus_sales.csv")

print("=" * 40)
print("      STATISTICAL DATA ANALYSIS")
print("=" * 40)

print("\n--- Dataset ---")
print(df.to_string(index=False))

print("\n--- Numerical Column Statistics ---")
for col in ["Units_Sold", "Revenue"]:
    print(f"{col} -> Mean: {df[col].mean():.2f} | Max: {df[col].max()} | Min: {df[col].min()}")

col = input("\nSelect column (Units_Sold / Revenue): ")

print(f"\n--- Summary for '{col}' ---")
print(f"Mean Value   : {df[col].mean():.2f}")
print(f"Maximum Value: {df[col].max()}")
print(f"Minimum Value: {df[col].min()}")

print("\n--- Record with Highest Value ---")
print(df.loc[df[col].idxmax()].to_string())

print("\n--- Record with Lowest Value ---")
print(df.loc[df[col].idxmin()].to_string())

print("=" * 40)
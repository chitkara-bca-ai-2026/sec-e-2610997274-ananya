import os
import pandas as pd
if not os.path.exists("campus_sales.csv"):
    sales = {
        "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar", "Apr", "Apr"],
        "City": ["Delhi", "Pune", "Delhi", "Pune", "Delhi", "Pune", "Delhi", "Pune"],
        "Units_Sold": [120, 90, 145, 105, 170, 115, 185, 130],
        "Revenue": [40000, 30000, 48000, 34000, 56000, 38000, 61000, 43000]
    }
    pd.DataFrame(sales).to_csv("campus_sales.csv", index=False)
df = pd.read_csv("campus_sales.csv")
line = "=" * 49
print(line)
print("            STATISTICAL DATA ANALYSIS")
print(line)
print("\n--- Dataset ---")
print(df.to_string(index=False))
print("\n--- Numerical Column Statistics ---")
for col in ["Units_Sold", "Revenue"]:
    print(f"{col} -> Mean: {df[col].mean():.2f} | Max: {df[col].max()} | Min: {df[col].min()}")
col = input("\nSelect column (Units_Sold / Revenue): ").strip()
if col == "Units_Sold" or col == "Revenue":
    print(f"\n--- Summary for '{col}' ---")
    print(f"Mean Value   : {df[col].mean():.2f}")
    print(f"Maximum Value: {df[col].max()}")
    print(f"Minimum Value: {df[col].min()}")
    print("\n--- Record with Highest Value ---")
    print(df.loc[df[col].idxmax()].to_string())
    print("\n--- Record with Lowest Value ---")
    print(df.loc[df[col].idxmin()].to_string())
else:
    print("Invalid column. Type Units_Sold or Revenue.")
print(line)
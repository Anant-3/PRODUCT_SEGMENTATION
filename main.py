
import pandas as pd

file_path = r"C:/Users/HP/Downloads/Online Retail.xlsx"

df = pd.read_excel(file_path)

print("\n--- DATASET PREVIEW ---")
print(df.head())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- DATASET INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- BASIC STATISTICS ---")
print(df.describe())








df.columns  = df.columns.str.strip()


print("\n--- DATA VALIDATION ---")

print("Duplicate products:",
      df["StockCode"].duplicated().sum())

print("Missing values:")
print(df.isnull().sum())

print(df.columns)
print("Invalid quantities:",
      (df["Quantity"] <= 0).sum())


print(df.columns)
print("Invalid revenue:",
      (df["UnitPrice"] <= 0).sum())


print(df.columns)
print("Missing product IDs:",
      df["StockCode"].isnull().sum())


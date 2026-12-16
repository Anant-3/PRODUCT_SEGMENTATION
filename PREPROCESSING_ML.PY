
import pandas as pd
import numpy as np
import os

print("Libraries imported successfully!")



# Load the original dataset

file_path = r"C:/Users/HP/Downloads/Online Retail.xlsx"


df = pd.read_excel(file_path)

print("Dataset loaded successfully!")

print("Original dataset shape:", df.shape)

print(df.head())



print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

print("\n--- NEGATIVE QUANTITY ---")
print((df["Quantity"] < 0).sum())

print("\n--- ZERO OR NEGATIVE PRICE ---")
print((df["UnitPrice"] <= 0).sum())

print("\n--- CANCELLED INVOICES ---")
print(
    df["InvoiceNo"].astype(str)
    .str.upper().str.startswith("C").sum()
)



# Remove exact duplicate records

before_duplicates = len(df)

df = df.drop_duplicates()

after_duplicates = len(df)

print("Duplicate rows removed:",
      before_duplicates - after_duplicates)

print("Shape after removing duplicates:",
      df.shape)





# Remove records without product identifiers

df = df.dropna(subset=["StockCode"])

# Remove records without product descriptions

df = df.dropna(subset=["Description"])

# Clean product descriptions

df["Description"] = (
    df["Description"]
    .astype(str)
    .str.strip()
)

# Remove empty descriptions

df = df[df["Description"] != ""]

# CustomerID is intentionally retained even when missing

print("Missing values after cleaning:")
print(df.isnull().sum())

print("Shape:", df.shape)





# Convert product and invoice identifiers to strings

df["StockCode"] = df["StockCode"].astype(str).str.strip()

df["InvoiceNo"] = df["InvoiceNo"].astype(str).str.strip()

# Convert numeric columns

df["Quantity"] = pd.to_numeric(
    df["Quantity"], errors="coerce"
)

df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"], errors="coerce"
)

# Convert date column

df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

print(df.dtypes)






# Remove rows with invalid numeric values

df = df.dropna(
    subset=["Quantity", "UnitPrice", "InvoiceDate"]
)

# Identify cancelled invoices

cancelled = (
    df["InvoiceNo"]
    .str.upper()
    .str.startswith("C")
)

print("Cancelled transactions:", cancelled.sum())

# Keep only valid positive sales

df = df[
    (~cancelled) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()

print("Valid sales records:", len(df))

print("Final transaction dataset:", df.shape)






# Calculate total sales amount

df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

# Extract date-related information

df["Year"] = df["InvoiceDate"].dt.year

df["Month"] = df["InvoiceDate"].dt.month

df["Day"] = df["InvoiceDate"].dt.day

df["Hour"] = df["InvoiceDate"].dt.hour

print(df[
    ["StockCode", "Quantity", "UnitPrice", "TotalAmount"]
].head())







# Calculate total sales amount

df["TotalAmount"] = df["Quantity"] * df["UnitPrice"]

# Extract date-related information

df["Year"] = df["InvoiceDate"].dt.year

df["Month"] = df["InvoiceDate"].dt.month

df["Day"] = df["InvoiceDate"].dt.day

df["Hour"] = df["InvoiceDate"].dt.hour

print(df[
    ["StockCode", "Quantity", "UnitPrice", "TotalAmount"]
].head())





# Aggregate transaction records by product

product_df = df.groupby("StockCode").agg(

    Description=("Description", "first"),

    TotalQuantity=("Quantity", "sum"),

    TotalRevenue=("TotalAmount", "sum"),

    AveragePrice=("UnitPrice", "mean"),

    TransactionCount=("InvoiceNo", "nunique"),

    CustomerCount=("CustomerID", "nunique"),

    AverageQuantity=("Quantity", "mean")

).reset_index()

# Display product-level dataset

print("\n--- PRODUCT LEVEL DATASET ---")

print(product_df.head())

print("\nProduct dataset shape:")

print(product_df.shape)









# Create output directory

os.makedirs("outputs", exist_ok=True)

# Save cleaned transaction dataset

df.to_csv(
    "outputs/cleaned_transactions.csv",
    index=False
)

# Save product-level dataset

product_df.to_csv(
    "outputs/product_features.csv",
    index=False
)

print("\nFiles saved successfully!")

print("1. cleaned_transactions.csv")

print("2. product_features.csv")






print("\n========== FINAL DATASET REPORT ==========")

print("Total transactions:", len(df))

print("Total unique products:", product_df["StockCode"].nunique())

print("Missing values:")
print(product_df.isnull().sum())

print("\nStatistical summary:")
print(product_df.describe())

print("\nTop 10 products by revenue:")
print(
    product_df.nlargest(10, "TotalRevenue")[
        ["StockCode", "Description", "TotalRevenue"]
    ]
)

print("\nTop 10 products by quantity:")
print(
    product_df.nlargest(10, "TotalQuantity")[
        ["StockCode", "Description", "TotalQuantity"]
    ]
)

print("\nDAY 2 PREPROCESSING COMPLETED!")







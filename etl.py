# “This script implements a simple ETL pipeline. It extracts sales data from a CSV file, 
# transforms it by removing duplicates and missing values while enforcing correct data types, and l
# oads the clean data into an SQLite database for further analysis.”




# df = df.drop_duplicates()
# replace With this ✅:
# df = df.drop_duplicates(
#     subset=["customer_name", "order_date", "amount", "region"])

# Because technical IDs like order_id can differ even when business data is duplicated. I removed duplicates using business keys to ensure data quality.


import pandas as pd
import sqlite3

# ---------------------------
# CONFIGURATION
# ---------------------------
CSV_FILE = "data/sales.csv"
DB_FILE = "sales.db"
TABLE_NAME = "sales"

# ---------------------------
# EXTRACT
# ---------------------------
print("🔹 Extracting data from CSV...")
df = pd.read_csv(CSV_FILE)

print("\nRaw Data:")
print(df)

# ---------------------------
# TRANSFORM
# ---------------------------
print("\n🔹 Cleaning data...")

# 1. Remove duplicate rows
df = df.drop_duplicates(
    subset=["customer_name", "order_date", "amount", "region"]
)


# 2. Handle missing values
df = df.dropna()

# 3. Convert date column to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# 4. Ensure amount is numeric
df["amount"] = pd.to_numeric(df["amount"])

print("\nCleaned Data:")
print(df)

# ---------------------------
# LOAD
# ---------------------------
print("\n🔹 Loading data into SQLite database...")

conn = sqlite3.connect(DB_FILE)
df.to_sql(TABLE_NAME, conn, if_exists="replace", index=False)
conn.close()

print("✅ ETL Pipeline Completed Successfully!")

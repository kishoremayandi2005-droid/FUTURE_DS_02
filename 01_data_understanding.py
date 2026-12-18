
import pandas as pd

# Load dataset
df = pd.read_csv("telco-customer-churn.csv")

print("=" * 50)
print("CUSTOMER CHURN DATA ANALYSIS")
print("=" * 50)

print("\n1. DATASET SHAPE")
print(df.shape)

print("\n2. FIRST 5 RECORDS")
print(df.head())

print("\n3. COLUMN INFORMATION")
print(df.info())

print("\n4. MISSING VALUES")
print(df.isnull().sum())

print("\n5. DUPLICATE RECORDS")
print(df.duplicated().sum())

print("\n6. CHURN DISTRIBUTION")
print(df["Churn"].value_counts())

print("\n7. STATISTICAL SUMMARY")
print(df.describe())

print("\nDATA UNDERSTANDING COMPLETED!")

import pandas as pd

df = pd.read_csv("telco-customer-churn.csv")

print("BEFORE CLEANING")
print("Missing values:", df["TotalCharges"].isnull().sum())

df["TotalCharges"] = df["TotalCharges"].fillna(0)

print("\nAFTER CLEANING")
print("Missing values:", df["TotalCharges"].isnull().sum())
print("Dataset shape:", df.shape)

df.to_csv("telco_customer_churn_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
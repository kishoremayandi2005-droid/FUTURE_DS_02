
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("telco_customer_churn_cleaned.csv")

print("=" * 50)
print("CUSTOMER CHURN PATTERN ANALYSIS")
print("=" * 50)

# Overall churn rate
churn_rate = (df["Churn"].value_counts(normalize=True) * 100)
print("\n1. OVERALL CHURN RATE")
print(churn_rate.round(2))

# Churn by contract
print("\n2. CHURN BY CONTRACT")
print(pd.crosstab(df["Contract"], df["Churn"], normalize="index").mul(100).round(2))

# Churn by payment method
print("\n3. CHURN BY PAYMENT METHOD")
print(pd.crosstab(df["PaymentMethod"], df["Churn"], normalize="index").mul(100).round(2))

# Churn by internet service
print("\n4. CHURN BY INTERNET SERVICE")
print(pd.crosstab(df["InternetService"], df["Churn"], normalize="index").mul(100).round(2))

# Average tenure by churn
print("\n5. AVERAGE TENURE")
print(df.groupby("Churn")["tenure"].mean().round(2))

# Average monthly charges by churn
print("\n6. AVERAGE MONTHLY CHARGES")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

print("\nCHURN ANALYSIS COMPLETED!")

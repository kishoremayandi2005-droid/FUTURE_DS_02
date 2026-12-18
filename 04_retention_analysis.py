
import pandas as pd

df = pd.read_csv("telco_customer_churn_cleaned.csv")

print("=" * 50)
print("CUSTOMER RETENTION ANALYSIS")
print("=" * 50)

# Create tenure groups
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-72 Months"]
)

print("\n1. CUSTOMER COUNT BY TENURE GROUP")
print(df["TenureGroup"].value_counts().sort_index())

print("\n2. CHURN RATE BY TENURE GROUP (%)")
print(
    pd.crosstab(
        df["TenureGroup"],
        df["Churn"],
        normalize="index"
    ).mul(100).round(2)
)

print("\n3. CUSTOMER COUNT BY CONTRACT")
print(df["Contract"].value_counts())

print("\n4. RETENTION RATE BY CONTRACT (%)")
print(
    (pd.crosstab(
        df["Contract"],
        df["Churn"],
        normalize="index"
    )["No"] * 100).round(2)
)

print("\nRETENTION ANALYSIS COMPLETED!")

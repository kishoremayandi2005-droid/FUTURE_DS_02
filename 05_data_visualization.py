
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("telco_customer_churn_cleaned.csv")

# Chart 1: Overall churn distribution
df["Churn"].value_counts().plot(
    kind="bar",
    title="Customer Churn Distribution"
)
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig("01_churn_distribution.png")
plt.show()

# Chart 2: Churn by contract
contract_churn = pd.crosstab(
    df["Contract"], df["Churn"], normalize="index"
) * 100

contract_churn.plot(
    kind="bar",
    stacked=True,
    title="Churn Rate by Contract"
)
plt.xlabel("Contract Type")
plt.ylabel("Percentage")
plt.tight_layout()
plt.savefig("02_churn_by_contract.png")
plt.show()

# Chart 3: Churn by tenure group
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 Months", "13-24 Months",
            "25-48 Months", "49-72 Months"]
)

tenure_churn = pd.crosstab(
    df["TenureGroup"], df["Churn"], normalize="index"
) * 100

tenure_churn["Yes"].plot(
    kind="bar",
    title="Churn Rate by Customer Tenure"
)
plt.xlabel("Tenure Group")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.savefig("03_churn_by_tenure.png")
plt.show()

print("All charts created and saved successfully!")

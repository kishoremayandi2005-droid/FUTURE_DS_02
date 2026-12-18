# FUTURE_DS_02
Customer Retention &amp; Churn Analysis using Python and Power BI | Future Interns Data Science &amp; Analytics Internship – Task 2.
# Customer Retention & Churn Analysis

**Future Interns | Data Science & Analytics Internship | Task 2**

## 1. Project Overview

This project focuses on analyzing customer data to identify churn patterns, understand customer retention trends, and provide actionable recommendations to reduce customer loss in a subscription-based telecommunications business.

## 2. Project Objectives

- Analyze customer churn and retention rates.
- Identify churn patterns across different contract types.
- Examine customer churn based on payment methods and internet services.
- Understand the relationship between customer tenure and churn.
- Suggest strategies to improve customer retention.

## 3. Dataset Information

- **Dataset:** Telco Customer Churn
- **Total Records:** 7,043
- **Total Columns:** 21
- **Target Variable:** Churn

## 4. Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Power BI
- Microsoft Excel

## 5. Data Cleaning & Preparation

The following data preparation activities were performed:

- Inspected the dataset structure and data types.
- Identified 11 missing values in `TotalCharges`.
- Filled the missing values with 0 because the corresponding customers had zero tenure.
- Checked for duplicate records.
- Confirmed that no duplicate records were present.
- Exported the cleaned dataset for further analysis.

## 6. Key Analysis & Findings

| Metric | Result |
|---|---:|
| Total Customers | 7,043 |
| Churned Customers | 1,869 |
| Churn Rate | 26.54% |
| Retention Rate | 73.46% |

### Churn by Contract Type

- Month-to-month: 42.71%
- One-year: 11.27%
- Two-year: 2.83%

### Additional Insights

- Electronic check users showed a churn rate of 45.29%.
- Fiber optic customers showed a churn rate of 41.89%.
- Customers with shorter tenure showed higher churn rates.
- Customers with longer-term contracts showed lower churn rates.

## 7. Power BI Dashboard

An interactive Power BI dashboard was developed to present the analysis through KPI cards and visualizations.

Dashboard includes:

- Total Customers
- Churned Customers
- Churn Rate
- Retention Rate
- Churn Rate by Contract
- Churn Rate by Internet Service
- Churn Rate by Payment Method
- Churn Rate by Tenure Group

## 8. Business Recommendations

1. Improve onboarding support for newly joined customers.
2. Encourage long-term subscriptions through loyalty benefits.
3. Improve the electronic payment experience.
4. Investigate service-related concerns among fiber optic customers.
5. Review pricing and customer satisfaction to improve retention.

## 9. Project Files

- Python scripts for data understanding, cleaning, churn analysis, retention analysis, and visualization.
- Original and cleaned datasets.
- Python-generated visualization charts.
- Power BI dashboard file.
- Final PDF project report.

## 10. Limitations

The dataset does not contain explicit customer-stated reasons for leaving. Therefore, the identified patterns represent associations and should not be interpreted as proven causes of churn.

## 11. Conclusion

This project demonstrates how Python and Power BI can be used to analyze customer churn, identify retention trends, and generate business recommendations. The findings can help businesses understand customer behavior and develop better customer retention strategies.

---

**Project By:** Kishore S  
**Organization:** Future Interns  
**Internship Track:** Data Science & Analytics  
**Task:** DS Task 2

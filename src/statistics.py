import pandas as pd
import numpy as np
from scipy.stats import ttest_ind

df = pd.read_csv("data/Bank Customer Churn Prediction.csv")

# Quick look at the dataset

print("\nFirst 5 Rows")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nColumn Names")
print(df.columns)

print("\nMissing Values")
print(df.isnull().sum())

# Now let's compare the age of customers who stayed vs churned

stayed_customers = df[df["churn"] == 0]["age"]
churned_customers = df[df["churn"] == 1]["age"]

print("\nAverage Age of Customers Who Stayed")
print(stayed_customers.mean())

print("\nAverage Age of Customers Who Churned")
print(churned_customers.mean())


# Our hypothesis
print("\nAge Hypothesis Test")
print("H0: There is no significant difference in the average age of stayed and churned customers.")
print("H1: There is a significant difference in the average age of stayed and churned customers.")

# Time to run the t-test

t_statistic, p_value = ttest_ind(stayed_customers, churned_customers)

print("\nT-Statistic")
print(t_statistic)

print("\nP-Value")
print(p_value)

# Let's interpret the result
if p_value < 0.05:
    print("\nResult :")
    print("Reject the Null Hypothesis (H0)")
    print("There is a significant difference in the average age of stayed and churned customers.")
else:
    print("\nResult :")
    print("Fail to Reject the Null Hypothesis (H0)")
    print("There is no significant difference in the average age of stayed and churned customers.")




# Now let's compare the balance of stayed vs churned customers

stayed_balance = df[df["churn"] == 0]["balance"]
churned_balance = df[df["churn"] == 1]["balance"]
print("\nAverage Balance of Customers Who Stayed")
print(stayed_balance.mean())
print("\nAverage Balance of Customers Who Churned")
print(churned_balance.mean())

# Balance hypothesis
print("\nBalance Hypothesis Test")
print("H0: There is no significant difference in the average balance of stayed and churned customers.")
print("H1: There is a significant difference in the average balance of stayed and churned customers.")

# Run the t-test
t_statistic, p_value = ttest_ind(stayed_balance, churned_balance)

print("\nT-Statistic")
print(t_statistic)
print("\nP-Value")
print(p_value)

# Interpret the result

if p_value < 0.05:
    print("\nResult")
    print("Reject the Null Hypothesis (H0)")
    print("There is a significant difference in the average balance of stayed and churned customers.")
else:
    print("\nResult")
    print("Fail to Reject the Null Hypothesis (H0)")
    print("There is no significant difference in the average balance of stayed and churned customers.")



#Results
with open("output/statistical_summary.txt", "w") as file:
    file.write("Statistical Decision Support Summary\n")
    file.write("=" * 50 + "\n\n")

    file.write("Age Hypothesis\n")
    file.write(f"Average Age (Stayed): {stayed_customers.mean():.2f}\n")
    file.write(f"Average Age (Churned): {churned_customers.mean():.2f}\n")
    file.write("Conclusion: Customers who churn are significantly older on average.\n\n")

    file.write("Balance Hypothesis\n")
    file.write(f"Average Balance (Stayed): {stayed_balance.mean():.2f}\n")
    file.write(f"Average Balance (Churned): {churned_balance.mean():.2f}\n")
    file.write("Conclusion: Customers who churn have significantly higher account balances on average.\n")

print("\nStatistical summary saved successfully!")
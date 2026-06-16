import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Mat Plot lib/Employee_Data.csv")


# Line Chart 
sorted_df = df.sort_values("Age")

plt.plot( sorted_df["Age"], sorted_df["Salary"] )
plt.title("Age VS Salary Trend")

plt.xlabel("Age")
plt.ylabel("Salary")

plt.show()


# Create Bar Chart of employee count on the basis of there gender.
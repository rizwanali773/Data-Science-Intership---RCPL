import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Mat Plot lib/Employee_Data.csv")


# Histogram
plt.hist( df["Salary"], bins=10 )

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Employee count")

plt.show()
import pandas as pd
import matplotlib.pyplot as plt
# Scatter Plot

df = pd.read_csv("Mat Plot lib/Employee_Data.csv")

plt.scatter( df["Experience_Years"], df["Salary"] )

plt.title("Experiance V/S Salary, Scatter Plot: ")
plt.xlabel("Experiance (Year)")
plt.ylabel("Salary")

plt.show()
# print( df.columns )

'''
Create Bar chart of gender colum: on x-axis Gender, on y-axis Number of Employee
'''
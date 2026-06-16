import pandas as pd
import matplotlib.pyplot as plt

# Bar Chart

df = pd.read_csv("Mat Plot lib/Employee_Data.csv")


plt.figure( figsize=(8, 5) )

dept_count = df["Department"].value_counts()
plt.bar( dept_count.index, dept_count.values )

plt.title("Employee per Department")
plt.xlabel("Department")
plt.ylabel("Number of Employee")

plt.show()
'''
Create Bar chart of gender colum: on x-axis Gender, on y-axis Number of Employee
'''

import pandas as pd
import matplotlib.pyplot as plt

# Bar Chart

df = pd.read_csv("Mat Plot lib/Employee_Data.csv")

gender_count = df["Gender"].value_counts()
plt.bar( gender_count.index, gender_count.values )

plt.title("Gender with emp count")
plt.xlabel("Gender")
plt.ylabel("Number of Employee")

plt.show()
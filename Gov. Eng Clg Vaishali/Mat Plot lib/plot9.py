import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Mat Plot lib/Employee_Data.csv")


# Bar Chart
gender_count = df["Gender"].value_counts()

plt.bar( gender_count.index , gender_count.values )
plt.title("Gender Distribution")

plt.xlabel("Gender")
plt.ylabel("Employee count")
plt.grid()

plt.show()
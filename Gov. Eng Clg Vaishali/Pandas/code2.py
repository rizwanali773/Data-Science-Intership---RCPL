import pandas as pd

df = pd.read_excel("Pandas/Employee_Data.xlsx")
# print(df)

print(df.shape)        # (rows, columns)
print( df.columns )
print( df.info() )

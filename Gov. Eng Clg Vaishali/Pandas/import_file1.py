'''
1. csv: Comma Separated Values
2. json: java script object notaion
3. xlsx: Excell file
'''

import pandas as pd

df = pd.read_excel("Pandas/Employee_Data.xlsx")

# print( df )     # Print the entire data frame:

print( df.shape )   
print( df.columns )
print( df.info() )
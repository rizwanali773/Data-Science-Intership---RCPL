'''
Data Frame: A Data Frame is a 2-Dimensional, tabular data structure in Pandas.
'''

import pandas as pd

# Data frame:
data = {
    "Name": ["Aman", "Ravi", "Neha", "Pooja"],
    "Age": [21, 22, 20, None],
    "Marks": [98, 78, 88, 93]
}

df = pd.DataFrame( data )

print( data , end="\n\n\n")
print( df )

# Basic Info all the functions also available in series data structure

print("Shape: ", df.shape )
print("Size: ", df.size )
print("Columns: ", df.columns )
print("Index: ", df.index )
print("Data Type: ", df.dtypes )
print( type( df ) )
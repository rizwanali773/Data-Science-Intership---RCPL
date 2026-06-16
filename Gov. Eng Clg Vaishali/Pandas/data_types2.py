'''
Pandas: Pandas is a powerful and widely-used python library designed for:
    1. Data Manipulation( Cleaning, Transforming, and structuring data)
    2. Data Analysis( Identifing patterns, trends and extracting insights )


Core Data Structures in Pandas:
    1. Series (1-D Array)
    2. Data Frame (2-D Array)


A Pandas series is like a column in a table. It is a one-dimensional array
    holding data of any type.

    - Every thing store inside series will get indexing by default.

'''

import pandas as pd

# Series from Dictionary
s_dict = pd.Series({
    "Math": 90,
    "Science": 85,
    "English": 88,
    "Sanskrit": 88
})


print( s_dict ) 
print( type(s_dict) )
print( s_dict.dtype )
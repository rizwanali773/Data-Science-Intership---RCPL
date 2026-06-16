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

# series with missing values
s_nan = pd.Series( [ 10, 20, None, 40, None ] )

print( s_nan )
print( s_nan.dtype , end="\n\n\n")
print( s_nan.fillna(0) , end="\n\n\n")


import numpy as np

arr = np.array( [2, 4, 6, 8] )
s_numpy = pd.Series( arr )
print( s_numpy )
print( type( s_numpy ) )  

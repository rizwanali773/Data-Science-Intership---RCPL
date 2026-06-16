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

# series with custom Index:
p = pd.Series( [500, 600, 700], ['A', 'B', 'C'] )

print( p )
print( p.dtype, end="\n\n\n" )


# series with missing values
s_nan = pd.Series( [ 10, 20, None, 40, None ] )

print( s_nan )
print( s_nan.dtype )
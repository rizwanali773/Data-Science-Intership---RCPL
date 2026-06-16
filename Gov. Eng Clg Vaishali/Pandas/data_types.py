'''
Pandas: Pandas is a powerful and widely-used python library designed for:
    1. Data Manipulation( Cleaning, Transforming, and structuring data)
    2. Data Analysis( Identifing patterns, trends and extracting insights )


Core Data Structures in Pandas:
    1. Series (1-D Array)
    2. Data Frame (2-D Array)


'''

import pandas as pd

# Integer Series
s_int = pd.Series( [10, 20, 30, 40] )
print( s_int )          # [10, 20, 30, 40]
print( s_int.dtype, end="\n\n\n" )    # Data type: int64


# Float series:
s_float = pd.Series( [ 10.5, 20.3, 20.0 ] )
print( s_float )     
print( s_float.dtype , end="\n\n\n")  # Data type: float64


# Object type
s_mix = pd.Series( [10, 20, 23.5, 45.6, "Python", True, False] )
print( s_mix )
print( s_mix.dtype )
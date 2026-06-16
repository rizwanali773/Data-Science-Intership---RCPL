'''
Pandas: Pandas is a powerful and widely-used python library designed for:
    1. Data Manipulation( Cleaning, Transforming, and structuring data)
    2. Data Analysis( Identifing patterns, trends and extracting insights )

Functions of Series Data Structure:

1. isnull(): The isnull() function is use to indentify missing values in a 
                Pandas. It return Boolean result.

2. notnull(): The notnull() function checks whether values are not missing 
                in a Pandas series or Data frame. 

3. size(): The size function returns the total number of elements present in 
            Series or DataFrame.
        
        - It count every value, including missing value like NaN or None.

4. count(): The count() function returns the number of non-missing values 
            in a Series of DataFrame.

'''

import pandas as pd

s = pd.Series( [ 10, 12, 14, None, 17, None ] )

# isnull():
print( s.isnull() , end="\n\n\n")

# notnull():
print( s.notnull() , end="\n\n\n")

# size:
print( s.size )

# count():
print( s.count() )

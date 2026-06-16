'''
Pandas: Pandas is a powerful and widely-used python library designed for:
    1. Data Manipulation( Cleaning, Transforming, and structuring data)
    2. Data Analysis( Identifing patterns, trends and extracting insights )

Functions of Series Data Structure:

1. sum(): Return the toatal of all numeric values in a Series, ignoring 
            missing values.

2. mean(): Calculate the avg of all non-missing numberic values in a Series

3. max():  Return the largest value present in the Series, excluding 
            missing value.

4. min(): Returns the smallest value present in the Series, excluding
            missing value

5. dropna(): Remove all missing(NaN/None) values for the series.

6. fillna(): Replaces missing values in the series with a specific value.

'''

import pandas as pd

s = pd.Series( [ 10, 12, 14, None, 17, None ] )

# Statistical operations (NaN Ignored):
print("Sum: ", s.sum() )
print("Mean: ", s.mean() )
print("Max: ", s.max() )
print("Min: ", s.min() , end='\n\n\n')

# Remove missing values
s_drop = s.dropna()
print( s_drop , end="\n\n\n" )

# Fill missing values:
s_fill = s.fillna( 0 )
print( s_fill ) 
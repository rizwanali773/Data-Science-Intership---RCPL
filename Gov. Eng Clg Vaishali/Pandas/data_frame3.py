'''
Data Frame: A Data Frame is a 2-Dimensional, tabular data structure in Pandas.
'''

import pandas as pd

# Data frame:
data = [ ["Vini", 28, 'Data Scientist'], ["Kishan", 29, 'Data Engineer'], ["Neha", 30, 'Data Analyst'] ]
col = [ 'Name', 'Age', 'Post']

df = pd.DataFrame( data, columns=col )



print( df.head() , end="\n\n\n" )

print( df.tail() )
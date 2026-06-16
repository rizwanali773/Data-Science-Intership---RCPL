'''
View V/s Copy:

A view is a new way of looking at the same data in memory:
- No new memory is created.
- Both arrays point to the same underlying data
- Change in one --> reflected in the other


A Copy is a compltely new array with its own memory.
- New memory is allocated
- Original and new array are indepenent
- Changes do not affect each other

'''

import numpy as np

arr = np.array( [10, 20, 30, 40] )

v = arr.view( )

print( arr )    # 10, 20, 30, 40] 
v[2] = 300
print( arr, end="\n\n\n" )    # 10, 20, 300, 40] 


#===============================================================

arr = np.array( [10, 20, 30, 40] )
c = arr.copy()

print( arr )
c[2] = 200
print( arr )


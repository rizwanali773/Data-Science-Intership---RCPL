# Broadcasting / Vectorization

import numpy as np
arr1 = np.array( [10, 20, 30, 40] )

# insert value in given matrix using insert() function
arr2 = np.insert( arr1, 2, 25 )

print( arr1 ) # [10, 20, 30, 40] 
print( arr2, end="\n\n\n") # [10, 20, 25, 30, 40] 


# delete element at specefic index:
arr3 = np.delete( arr1, 1 ) 

print( arr1 ) # [10, 20, 30, 40]
print( arr3 ) # [10, 30, 40]

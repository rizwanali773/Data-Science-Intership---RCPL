# Broadcasting / Vectorization

import numpy as np

arr1 = np.array( [ [1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12] ] )

# delete 1st row in given 2d array
arr2 = np.delete( arr1, 1, axis=0 )

# print( arr1 , end="\n\n\n")
# print( arr2 , end="\n\n\n")



# delete 1st column in given 2d array
arr3 = np.delete( arr1, 2, axis=1 )

print( arr1 , end="\n\n\n") 
print( arr3 )
# Broadcasting / Vectorization

import numpy as np

arr1 = np.array( [ [1, 2, 3, 4], [4, 5, 6, 7] ] )

# Insert a new row at index 1:
nw = [7, 8, 9, 10]

arr2 = np.insert( arr1, 1, nw, axis=0 )

print( arr1 , end="\n\n\n")
print( arr2 , end="\n\n\n")





# Broadcasting / Vectorization
'''
reshape(): this function is use to change the shape(structure) of an array
            without changing its data.

            - Elements remain the same.
            - Only rows and columns arrangement will change.

            order = 'C' --> Row-major (default)
                [1, 2, 3]
                [4, 5, 6]
                [7, 8, 9]
                [10, 11, 12]


            order = 'F' --> Column-majour
                Column-majour
                    [1, 4, 7, 10]
                    [2, 5, 8, 11]
                    [3, 6, 9, 12]
'''

import numpy as np
arr1 = np.array( [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] )

print( arr1 )
print( arr1.shape, end="\n\n\n")

# reshaping arr1 in (4, 3) matrix
# arr2 = arr1.reshape( 4, 3, order='C' )
arr2 = arr1.reshape( 4, 3 )
print( arr2, end="\n\n\n" )


# reshaping arr1 in (3, 4) matrix
arr3 = arr1.reshape( 3, 4, order='F' )
print( arr3 )
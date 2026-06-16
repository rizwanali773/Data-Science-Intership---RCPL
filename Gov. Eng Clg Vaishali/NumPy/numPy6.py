import numpy as np

'''
array[ row_slice , column_slice ]

 Column


   ↆ Row|      
        |     0  1  2 --> Column
--------|------------------------
    0   |    [1, 2, 3] 
    1   |    [4, 5, 6] 
    2   |    [7, 8, 9] 

'''

a = np.array( [ [1, 2, 3] , [4, 5, 6], [7, 8, 9] ] ) 

print( a[ :, : ], end="\n\n" )  # [1, 2, 3] , [4, 5, 6], [7, 8, 9]

print( a[ 0, : ], end="\n\n" )   # [1, 2, 3]

print( a[0:2, : ], end="\n\n" )  # [1, 2, 3] , [4, 5, 6]

print( a[ : , 1 ], end="\n\n" ) # [2, 5, 8] 

print( a[ : , 0:2 ], end="\n\n" ) # [1, 2] , [4, 5], [7, 8]

print( a[ 0:2, 1:3 ], end="\n\n" ) # [2, 3], [5, 6]






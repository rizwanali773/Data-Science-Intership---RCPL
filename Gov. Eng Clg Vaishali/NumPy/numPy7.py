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

print( a[ ::2, 1 ], end="\n\n" )  # 

print( a[ :, ::2 ], end="\n\n" )  # 

print( a[ ::2, ::2 ], end="\n\n" )  # 

print( a[ -1, : ], end="\n\n" )  # 

print( a[ :, -1 ], end="\n\n" )  # 

print( a[ -2:, -2: ], end="\n\n" )  # 

print( a[ ::-1, : ], end="\n\n" )  # 

print( a[ :, ::-1 ], end="\n\n" )  # 

print( a[ ::-1, ::-1 ], end="\n\n" )  # 

print( a[ 1, 1:3 ], end="\n\n" )  # 

print( a[ 0:2, 2 ], end="\n\n" )  # 

print( a[ 0:2, 2 ], end="\n\n" )  # 













import numpy as np 

a = np.array( [1, 2, 3] )

b = np.array( [ [10], 
               [20], 
               [30] ] )


print( a.shape )
print( b.shape )

print( a * b )
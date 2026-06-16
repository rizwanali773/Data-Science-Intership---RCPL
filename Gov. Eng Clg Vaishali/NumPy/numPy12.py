'''
Broadcasting:
    Broadcasting allows NumPy to perform operations on arrays of 
    different shapes without using loops:
'''

import numpy as np

a = np.array( [1, 2, 3, 4] )

print( a + 4 )  # [1, 2, 3, 4] + [4, 4, 4, 5] = [5, 6, 7, 8]
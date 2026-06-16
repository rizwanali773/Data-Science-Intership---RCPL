'''
Array Dimensions in NumPy:
    The dimension of an array(also called rank) tells youo how many indices you need
    access an element
    
    0D -->  No index needed
    1D -->  One index needed
    2D -->  Two indices needed
    3D -->  Three indices needed
    
    - ndim(): this function retrun the number of dimension in given array:
'''

# np is a alias name were numpy module is imported
import numpy as np

arr = np.array( 5 )      # 0-D array

arr1 = np.array( [1, 2, 3, 4] ) # 1-D array

arr2 = np.array( [ [1, 2, 3], 
                  [4, 5, 6] ])  # 2-D Array

print( arr )
print( arr.ndim ) # 0
print()

print( arr1 )
print( arr1.ndim )    # 1
print()

print( arr2 )
print( arr2.ndim )    # 2

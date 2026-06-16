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

# We can pas a list, tuple  or any array like object in array() function. and it will 
#   Typecast  to ndarray.

arr = np.array( 5 )      # 0-D array
arr1 = np.array( [1, 2, 3, 4] ) # 1-D array
arr2 = np.array( [ [1, 2, 3], [4, 5, 6] ])  # 2-D Array

print( arr2 )   # Entire array
print( arr2.shape ) # return number of row's and colum's
print( arr2.ndim )  # number of dimension
print( arr2.dtype ) # return type of data stored inside array

print( type(arr) )  # type of array object
print( type(arr1) )
print( type(arr2) )

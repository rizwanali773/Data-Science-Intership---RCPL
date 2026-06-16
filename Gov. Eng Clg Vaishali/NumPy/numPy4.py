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

import numpy as np

arr = np.array( 5 )      # 0-D array
arr1 = np.array( [1, 2, 3, 4] ) # 1-D array
arr2 = np.array( [ [1, 2, 3], [4, 5, 6] ])  # 2-D Array


'''
 Iterators of NumPy: 
 An iterator allows you to access elements of an N-dimensional array one by one wihout
    using nested loops.
'''

# Iterator for 1-D array
for i in range( len(arr1) ):    
    print( arr1[i], end=" " )
    

print()
for i in arr1:
    print( i , end= " ")


# Iterator for 2-D array
print('\n')

for i in range( arr2.shape[0] ):
    for j in range( arr2.shape[1] ):
        
        print( arr2[i][j], end=" " )
    
    print()
    
    
print("\n")

for i in arr2:
    for j in i:
        print( j, end=" ")
    
    print()

'''
Data types in numPy:

i for integer
b for boolean
u for unsigned integer
f for float
c for complex float
m for timedelta
M for datatime
O for object
S for string
U for unicode string
V - memory

'''
import numpy as np

a = np.array( [1,2, 3] )
print(a)
print( a.dtype )    # int

b = np.array( [True, False, True] )    
print(b)
print( b.dtype )    # bool

c = np.array( [1.2, 1.3, 3.9] )
print( c )
print( c.dtype )    # float

d = np.array( [1, 2, 3, 3.9] )
print( d )
print( d.dtype )    # float 



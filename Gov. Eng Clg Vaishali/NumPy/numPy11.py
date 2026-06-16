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

a = np.array( [ 1+2j, 3+4j ])
# print( a )
print( a.dtype )    # complex

b = np.array( [ "apple", "banana", "orange" ] )
# print( b )
print( b.dtype )    # string


c = np.array( [1, 2, 3, 1.4, 1.5, 4.6, 6.4, True, "Hello"] )
# print( c )
print( c.dtype )    # U32 -> Object


d = np.array( ["2026-01-01", "2026-12-12", "2024-12-12"] )
# print( d )
print( d.dtype )    # U10 -> date
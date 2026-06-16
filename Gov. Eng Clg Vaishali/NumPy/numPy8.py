import numpy as np

'''
NumPy provides build-in mathematical functions to perform fast
calculations on array without loops.

'''

a = np.array( [10, 20, 30]  ) 
b = np.array( [2, 4, 5] )


print( np.add( a, b ), end= "\n\n" )

print( np.subtract( a, b ), end= "\n\n" )

print( np.multiply( a, b ), end= "\n\n" )

print( np.divide( a, b ), end= "\n\n" )

print( np.power( a, 2 ), end= "\n\n" )

print( np.sqrt( np.abs(b) ), end="\n\n" )

c = np.array( [12, 45, -12, -23] )
print(  np.abs(c) , end="\n\n" )









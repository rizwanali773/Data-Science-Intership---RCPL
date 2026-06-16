import numpy as np

'''
    [ start : end : step ]
'''
#              0,  1,  2,  3,  4
a = np.array( [10, 20, 30, 40, 50] )
#              -5, -4, -3, -2, -1

print( a[:] )   # [10, 20, 30, 40, 50]
print( a[1:4] ) # [20, 30, 40]
print( a[:3] )  # [10, 20, 30]
print( a[ 2: ] ) # [30, 40, 50]
print( a[ ::2 ] )   # [10, 30, 50]
print( a[ ::3 ] )   # [10, 40]
print( a[ -1 ] )    # 50
print( a[ -2: ] )   # [40, 50]
print( a[ -3: ] )   # [30, 40, 50]






import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [6, 8]])

dot_res = np.dot( a, b )
print( "Dot product: ", dot_res )


det_a = np.linalg.det( a )
print("Determinant of A: ", det_a )


inv_a = np.linalg.inv( a )
print("Inverse of a: ", inv_a )
'''
y = sin x
y = cos x
y = tan x

'''

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace( 0, 2*np.pi )

plt.plot( x, np.sin(x), label="Sin(x)" )
plt.plot( x, np.cos(x), label="Cos(x)" )
plt.plot( x, np.tan(x), label="Tan(x)" )

plt.ylim( -5, 5 )
plt.legend()
plt.grid()
plt.show()


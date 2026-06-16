import numpy as np
import matplotlib.pyplot as plt

x = np.linspace( 0, 10 )
y = x**3

plt.plot( x, y )

plt.title("Graph of y = x^3 ")

plt.ylim( 0, 1000 )
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

plt.grid()
plt.show()



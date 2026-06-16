import numpy as np
import matplotlib.pyplot as plt

x = np.linspace( -10, 10 )
y = 2*x + 3

plt.plot( x, y )

plt.title("Graph of y = 2x + 3 ")

plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

plt.grid()
plt.show()


# Ploat a graph of y = x^3

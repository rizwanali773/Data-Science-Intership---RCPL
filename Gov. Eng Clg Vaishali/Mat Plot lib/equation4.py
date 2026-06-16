import numpy as np
import matplotlib.pyplot as plt

x = np.linspace( 0, 2*np.pi )

y = np.sin(x)

plt.figure( figsize=(8, 5) )

plt.plot(x, y, color='red', linestyle='--')

plt.title("Sin Graph", fontsize=15)
plt.xlabel("X-Axis")
plt.ylabel("Y-Axis")

plt.grid()
plt.show()


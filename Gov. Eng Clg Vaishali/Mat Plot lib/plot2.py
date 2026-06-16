import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ---------------- PARAMETERS ----------------
C = 0.20
k = 2.0        # snake wave
omega = 2.0
p = 3.0        # color bands

# Snake grid
y = np.linspace(-4, 4, 200)
theta = np.linspace(0, 2*np.pi, 30)
Y, TH = np.meshgrid(y, theta)

# Snake radius
R = C * np.sqrt(np.maximum(0, -np.abs(Y) + 4))

# Water grid
xw = np.linspace(-4, 4, 80)
yw = np.linspace(-4, 4, 80)
XW, YW = np.meshgrid(xw, yw)

# ------------------------------------------------

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection='3d')

def update(frame):
    ax.clear()
    t = frame * 0.08

    # 🌊 WATER SURFACE
    ZW = 0.2 * np.sin(0.8*XW + t) + 0.2 * np.cos(0.8*YW - t)

    ax.plot_surface(
        XW, YW, ZW,
        color='deepskyblue',
        alpha=0.45,
        linewidth=0
    )

    # 🐍 SNAKE (below water)
    X = np.sin(k*Y - omega*t) + R * np.cos(TH)
    Z = -0.4 + R * np.sin(TH)

    # Yellow–Black bands
    bands = np.sin(p*Y - t)
    colors = np.zeros((*bands.shape, 4))
    colors[bands > 0] = [1, 1, 0, 1]   # Yellow
    colors[bands <= 0] = [0, 0, 0, 1]  # Black

    ax.plot_surface(
        X, Y, Z,
        facecolors=colors,
        linewidth=0,
        antialiased=False
    )

    # Scene settings
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_zlim(-1.2, 1)
    ax.view_init(elev=30, azim=45)
    ax.set_axis_off()

ani = FuncAnimation(fig, update, frames=150, interval=50)
plt.show()

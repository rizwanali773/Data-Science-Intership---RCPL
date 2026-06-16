'''
Data visualization means showing data in graphical form so that:
    - Patterns are easy to understand
    - Comparisons are clear
    - trends are visible quickly

    Example:
        1. Line graph
        2. Bar Chart
        3. Pie CHart
        4. Histogram


Install Mat Plot lib:

        pip install matplotlib

'''


import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 22, 20, 25, 30]

plt.plot( x, y )
plt.show()
'''
The random module provides functions that implement pseudo-random number generators for various
distributions.

methods of random module:
    1. randinit() : It generators random number between given range
    2. uniform()  : It generators random decimal number between given range
    3. choice()   : This function is use to pick random number from given list or Array:
    4. choices()  : 
'''


import random

# for list
li = ["Apple", "Orange", "Banana", "Pine-Apple", "Mango"]
print( random.choice( li ) )


# for array
import numpy as np
arr = np.array( [23, 89, 56, 12, 77, 85, 99, 90, 76, 56] )

print( random.choice( arr ) )   # simple and works for small lists/array
print( np.random.choice( arr ) )    # is better when large data set in imported in code




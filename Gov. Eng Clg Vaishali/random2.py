'''
The random module provides functions that implement pseudo-random number generators for various
distributions.

methods of random module:
    1. randinit()
    2. uniform()
    3. choice()
    4. choices()
'''


import random

num = random.uniform( 0.0, 1.0 )

print( num )

print( round(num, 3) )

print(f"{num:.3f}")


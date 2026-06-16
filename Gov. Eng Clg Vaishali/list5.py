'''
Sum of List Elements
Problem: Write a program to calculate the sum of all elements in a list.
Example: [1, 2, 3, 4] → 10

Find Maximum and Minimum
Problem: Write a program to find the largest and smallest number in a list.
Example: [5, 1, 9, 3] → Max: 9, Min: 1

Count Occurrences
Problem: Count how many times a given number appears in a list.
Example: [1, 2, 2, 3, 2], number 2 → 3

Reverse a List
Problem: Reverse a list without using the built-in reverse() function.
Example: [1, 2, 3] → [3, 2, 1]

Check Palindrome List
Problem: Check whether a list reads the same backward as forward.
Example: [1, 2, 3, 2, 1] → True
'''


li = [12, 34, 56, 89, 44, 90]

mi, ma = li[0], li[0]

for val in li:
    
    if( val > ma  ):
        ma = val
        
    if( val < mi ):
        mi = val
       
print("Min: ", mi)
print("Max: ", ma)  
        





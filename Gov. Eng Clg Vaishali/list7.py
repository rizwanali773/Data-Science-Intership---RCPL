'''
List Fuctions:

1. remove(): Removes the first occurrence of the specified element.
2. pop():   Remove and returns the element at the specified index;

4. reverse(): Reverse the order of the elements in the list.
5. sort(): Sorts the list in ascending order( or based on a custom key)

6. max():   return the maximum value from the list
7. min():   return the min value from the list
8. sum():   return sum of all element.

'''

li = [1, 8, 9, 3, 5, 6, 0, 4]

li.remove( 1 )
print( li )

val = li.pop( 3 )
print( val ) 
print( li )


li.sort() 
print("Sorted order: ", li )

# Aggregate function:
print("Max: ", max(li) )
print("Min: ", min(li) )
print("Sum: ", sum(li) )

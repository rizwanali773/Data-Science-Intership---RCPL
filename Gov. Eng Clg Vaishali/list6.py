'''
List Fuctions:

1. len():   Returns the length of the list.
2. list():  Creates a list as per the argument passed.
3. append(): Adds a single element to the end of the list.
4. extend(): Appends each elemnt of the iterable passed as an argument to the
                end of the list.
5. insert(): Inserts an element at the specified index.
6. count(): Returns how many times a given element repeats in the list.
7. index(): Returns the index of the first occurence of the given element.               

'''

li = [1, 8, 9, 3, 5, 6, 0, 4]

print("Length: ", len(li) )
print("List: ",  list("hello") )
print("List: ",  type(list("hello") ) )

# Modifying the list:
li.append( 12 )
print( li )

li.extend( [15, 17] ) 
print( li )

li.insert( 4, 15 )  # insert( index, val )
print( li )

# Counts and positions function for list:
print("Count: ", li.count(15) )
print("Index of 3: ", li.index(3) )

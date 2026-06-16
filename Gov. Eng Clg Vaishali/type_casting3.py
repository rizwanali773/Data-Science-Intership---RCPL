'''
1. int()
2. bool()   -->   dedicated for boolean data type
3. list()   -->   list is represent using  []
4. tuple()  -->   typle is represent using  ()
5. set()    -->   set is represent using  {}
6. ord()    -->     use to convert ASCII val to ASCII code
7. chr()    -->     use toconvert ASCII code to ASCII value
'''
print( bool(0) )    # False
print( bool(1) )    # True
print( bool("Hello") )    # True
print( bool("") )    # Empty string will return false

print( list("abc") )    # ['a', 'b', 'c']
print( list( (1,2,3) ) )    # [1, 2, 3]

print( tuple( [1, 2, 3] ))  # (1,2,3)
print( tuple( "abc" ))      # ('a', 'b', 'c')

print( set( [1, 2, 3] ))  # {1,2,3}
print( set( "abc" ))      # {'a', 'b', 'c'}

print( ord('A') )     # return ascii code of given character
print( chr(65) )     # return ascii character of given ascii code
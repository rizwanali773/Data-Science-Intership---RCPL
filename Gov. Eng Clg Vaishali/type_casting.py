'''
print("Enter name: ")
name = input()
print("Enter age: ")
age = input()

print(f"Name:  {name} ")
print(f"Age:  {age} ")

print( type( name ) )   # String type
print( type( age ) )    # String type

'''

'''
1. int()
2. bool()
3. list()
4. tuple()
5. set()
6. ord()
7. chr()
'''

name = input( "Enter name: " )
age = int( input("Enter age: " ) )

print(f"Name: {name}" )  # String   
print(f"Age: {age}" )    # Int

print( type( name ) )   # String type
print( type( age ) )    # Int type
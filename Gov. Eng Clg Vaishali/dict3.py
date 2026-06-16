'''
get():  Retrun value at given key:

clear(): Delete all items of the given dictionary

pop():  Delete given item with there key value.

update(): Update the older dictionary.

values(): Return all values of given dictionary.

keys():  Return all key values from given dictionar.
'''

dic = {'a': 1, 'b': 2, 'c': 3}

print( dic.get('a') )   # 1
print( dic.get('u', "Invalid input") )  # 0

print( dic.keys() )    # [a, b, c]

print( dic.values() )  # [1, 2, 3]

dic.pop('b')
print( dic )    # {'a': 1, 'c': 3 }

dic.clear()
print( dic )    # {}
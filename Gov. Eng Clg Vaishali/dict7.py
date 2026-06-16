

# WAP to swap key values with values in given dictionary:


'''
swap = {}

for i in dic:
    swap[ dic[i] ] = i
    
print( swap )
'''


dic = {'a': 1, 'b': 2, 'c': 3}

swap = {v: k for k, v in dic.items() }

print(swap)
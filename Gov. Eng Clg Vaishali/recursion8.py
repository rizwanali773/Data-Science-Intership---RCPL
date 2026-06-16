'''
li = [12, 45, 13, 18, 90, 67]
'''


def search( li, idx, key ):
    
    if idx == len(li):
        return -1
        
        
    if li[idx] == key:
        return idx
    
    else:
        return search( li, idx+1, key)
    

li = [12, 45, 13, 18, 90, 67]
key = 679

idx = search( li, 0, key)

print(f"Element {key} is found at index: {idx}")
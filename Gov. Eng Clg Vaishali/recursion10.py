
def bsearch( arr, low, high, key):
    
    if low > high:
        return -1
        
    mid = (low + high) // 2 
    
    if arr[mid] == key:
        return mid
        
    elif arr[mid] > key:
        return bsearch( arr, low, mid-1, key)
        
    else:
        return bsearch( arr, mid+1, high, key )


li = [10, 20, 30, 40, 60, 70]
key = 600

idx = bsearch( li, 0, len(li)-1, key )

print(f"Element {key} is founda at index: {idx} ")

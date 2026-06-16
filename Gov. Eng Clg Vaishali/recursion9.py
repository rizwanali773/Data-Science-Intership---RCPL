
def isSorted( li, idx ):
    if idx == len(li) -1:
        return True
        
    if li[idx] > li[idx+1]:
        return False
    
    else:
        return isSorted( li, idx+1 )
    
    
    

li = [10, 20, 30, 40, 40, 60, 70, 11]

if isSorted( li, 0 ) :
    print("Sorted: ")
    
else:
    print("Not ")


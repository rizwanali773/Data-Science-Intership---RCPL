# You need to implement recursive function add() which return sum of all list elements:



def add(li, n):
    if n == 0:
        return 0
    return li[n-1] + add(li, n-1)   
 


li = [1, 2, 3, 4, 5] 
    
print( add( li, len(li) )   )    

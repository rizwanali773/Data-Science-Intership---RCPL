'''

List:
    

'''


li = [[1, 2], [2, 3], [3, 4, 8, 4], [6, 4, 8] ] 


print( li[0][0] )   # 1
print( li[0][1] )   # 2
print( li[1][0] )   # 2
print( li[1][1] )   # 3
print( li[2][0] )   # 3
print( li[2][1], end='\n\n\n' )   # 4


# Iterator for 2d list:
for i in li:

    for j in i:
    
        print( j, end=" " ) 
        
    print( "", end='\n')

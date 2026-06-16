'''

Method Overloading:	Method name are same but paramers of method is different	

Method Overriding:	Method name are same and paramers of method is also same

'''



class Math:
    
    def add( self, a, b=0, c=0 ):
        return a+b+c
     
        

s1 = Math()

print("12 = ", s1.add( 12 ) )

print("12 + 10 = ", s1.add(12, 10) )
        
print("12 + 10 + 13 = ", s1.add(12, 10, 13) )     
        
        
        
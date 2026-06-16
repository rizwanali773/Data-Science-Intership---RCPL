'''

Method Overloading:	Method name are same but paramers of method is different	

Method Overriding:	Method name are same and paramers of method is also same

'''



class Math:
    
    # Method overloading in python
    # Its also known as generic function
    def add( self, *args ):
        
        total = 0
        for i in args:
            total += i
        
        return total
     
        

s1 = Math()

print("12 = ", s1.add( 12 ) )   # 12

print("12 + 10 = ", s1.add(12, 10) )    # 22
        
print("12 + 10 + 13 = ", s1.add(12, 10, 13) )  # 35

print("12 + 10 + 13 + 8 = ", s1.add(12, 10, 13, 8) )  #

print("12 + 10 + 13 + 9 + 8 = ", s1.add(12, 10, 13, 8, 9) )  # 


        
        
        
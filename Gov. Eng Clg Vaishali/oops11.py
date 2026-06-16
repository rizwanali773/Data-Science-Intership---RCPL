'''
Diamond Problem:
Create four classes to represent diamond problem:
'''

class A:
    def show( slef ):
        print("Class - A")
        

class B(A):
    def show( self ):
        print("Class - B")
        
        
class C(A):
    def show( self ):
        print("Class - C")
        
        
class D(B, C):
    pass
    
    
obj = D()
obj.show()

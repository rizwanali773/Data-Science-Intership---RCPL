'''
OOP's:  Object Orientec Programming System, i a programming paradigm that revolves around 
        the concept of real world objects.
        
        
Class:
    A class is a blueprint or template for creating objects.
    - It defines the structure or behavior of objects of a certain type.

Object:
    An object is an instance of a class. It is a concrete realization of the class blueprint.
  
  
Constructor:
    A constructor is a special method/function of a class that is automatically executed 
    when an object is created.
    
    - method: Function define inside class is called method:
    - In python, constructor method is named __init__()
'''

class Btech:
    
    def __init__( self ):       # Default-Constructor
        
        self.clgname = "GEC Vaishali"
        self.cource = "B.Tech"
        self.rno = 123
           
    def output( self ):               # Member function
        print("Clg Name: ", self.clgname )
        print("Cource: ", self.cource )
        print("Room Number: ", self.rno )
        
        

s1 = Btech()
s1.output()






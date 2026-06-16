'''
Inheritance:  To derive any quality, features or characteristics from family.

- It also supports additional features of extracting properties from the child class 
and using it into other derived class.


    Class: Parent
    
    Class: Child
       
Types of Inheritance:
1.  Single Inheritance: In this type of inheritance one child class inherits from one 
            parent class.

'''

class Vehicle:
    def start(self):
        print("Vehicle is starting: ")
        

class Car( Vehicle ):     # Single Inheritance    
    def drive(self):
        print("Car is driving" )
        
    

c = Car()

c.start()
c.drive()

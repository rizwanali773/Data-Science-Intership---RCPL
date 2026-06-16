'''
Create a user class with private attribute __password:
implement method:
	1. setPassword():
	2. getPassword():



private data members are define using:
	self.__pwd

'''

class User:
    
    def __init__( self, name, pwd ):
        self.name = name
        self.__pwd = pwd
        
    
    def setPassword(self, p):
        self.__pwd = p
        
    
    def getPassword( self ):
        return self.__pwd
    

u1 = User("Amit", "1234")

print("Old password: ", u1.getPassword() )

u1.setPassword("9876")

print("New password: ", u1.getPassword() )


'''
School Management system:
Student records must be prtected:

- Class Student
- Private memebr marks
- Only authorized methods can update marks

'''

class student:
    def __init__(self, name, mrk):
        self.name = name
        self.__mrk = mrk    # private
        
    def setData( self, m ):
        self.__mrk = m
        
    def getData( self ):
        return self.__mrk
        
        
s1 = student( "Rahul", 76 )

print( "Name: ", s1.name )
print( "Marks: ", s1.getData() )

s1.setData( 85 )

print()
print( "Name: ",  s1.name )
print( "Marks: ", s1.getData() )
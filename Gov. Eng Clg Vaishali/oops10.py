'''
Create a base class Shape with method area(). Create derived classes Circle and Rectangle
and override area()

'''


class Shape:
    
    def area( self ):
        print("Area of shape class: ")
    
    
class Rect(Shape):
    def area( self ):
        print("Area of Rect class: ")


class Circle(Shape):
    def area( self ):
        print("Area of Circle class: ")
        


s = Shape()
r = Rect()
c = Circle()

s.area()
r.area()
c.area()
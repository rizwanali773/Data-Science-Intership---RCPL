import random

li = ['~', '!', '@', '#', '$', '%', '^', '&', '*']

for i in range( 65, 92 ):
    li.append( chr(i) )
    

for i in range( 97, 123 ):
    li.append( chr(i) )
    
    
for i in range( 0, 10 ):
    li.append( str(i) )
    

s = int( input("Enter size of password you need to generate: ") )

temp = random.choices( li, k=s )

password = ""

for i in range( 0, s ):
    password += temp[i]
    
print( password )

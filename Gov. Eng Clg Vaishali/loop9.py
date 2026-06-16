


i=0
num = 11

while( i < num ):

    j=0
    while( j<num ):
        
        if( i == j or i+j == num-1 or i==0 or j==0 or i==num-1 or j==num-1 ):
            print(" * ", end=" ")

        else:
            print("   ", end=" ")
        
        j+=1

    print("")
    i+=1


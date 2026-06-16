



i=0
num = 7

while( i < num ):

    j=0
    while( j<num ):
        
        if( i>=j ):
            print(" * ", end=" ")

        else:
            print("   ", end=" ")
        
        j+=1

    print("")
    i+=1


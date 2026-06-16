
i=0
j=0
num = int( input("Enter size: " ) )

while ( i < num ):

    j=0
    while( j < num ):

        print(f"{i}{j}", end=" ")
        j += 1

    print("", end='\n')
    i += 1


    
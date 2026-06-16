import random

choice = 'y'
while( choice == 'y' ):

    choice = input("Enter 'y' to continue: ")

    rock = "Rock"
    paper = "Paper"
    scissor = "Scissor"


    p1 = int( input("Enter: 1 for Rock, 2 for Paper and 3 for Seasor: ") )

    if( p1 == 1 ):
        print( rock )
        
    elif( p1 == 2 ):
        print( paper )
        
    else:
        print( scissor )
        

    p2 = random.randint( 1, 3 )


    if( p2 == 1 ):
        print( rock )
        
    elif( p2 == 2 ):
        print( paper )

    else:
        print( scissor )
        
        

    if( p1 ==  p2 ):
        print("It's Tie !")
        
    elif ( (p1 == 1 and p2 == 3) or (p1==2 and p2==1) or (p1==3 and p2==2) ):
        print("You Win: ")

    else:
        print("Computer Win! ")
        
else:
    print(f"You enter {choice}, program terminated successfully:  ")


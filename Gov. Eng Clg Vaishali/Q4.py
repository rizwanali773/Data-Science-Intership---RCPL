'''
Create a program that takes a single character as input and 
determines whether it is a vowel or a consonant.
'''


x = input( "Enter character: " )

if( (x >= 'A' and x <= 'Z') or (x >= 'a' and x <= 'z') ):
    match x:
        case 'a' | 'e' | 'i' | 'o' | 'u' | 'A' | 'E' | 'I' | 'O' | 'U' :
            print("Vowel: ")

        case _:
            print("Consonant")
        

else:
    print("Invalid input: ")

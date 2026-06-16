'''
Create a program that takes a single character as input and 
determines whether it is a vowel or a consonant.
'''


x = input( "Enter character: " )

if( x =='a' or x =='e' or x=='i' or x=='o' or x=='u' or x =='A' or x =='E' or x=='I' or x=='O' or x=='U' ):
    print("Vowel")

elif( (x >= 'A' and x <= 'Z') or (x >= 'a' and x <= 'z') ):
    print("Consonant")

else:
    print("Special case")
'''
Implement a simple calculator program that takes two numbers and an 
operator (+, -, *, /) as input and performs the corresponding operation.
'''

# match - case

a = int( input("Enter 1st number: ") )
b = int( input("Enter 2ns number: ") )

op = input("Enter operation you need to perform: ")

match op:
    case '+':
        result = a+b

    case '-':
        result = a-b

    case '*':
        result = a*b

    case '/':
        if( b != 0 ):
            result = a/b
        else:
            result = "Error: Divided by Zero:"
    
    case _:     # Default case
        result = "Error: Invalid input: "

print(f"The result is {result} ")
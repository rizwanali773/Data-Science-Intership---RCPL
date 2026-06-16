'''
Create a program that determines whether a given year is a leap year or 
not. A leap year is divisible by 4, but if it is divisible by 100, it must 
also be divisible by 400.

'''

year = int( input("Enter year: ") )

if( year > 0 ):

    if( year % 4 == 0 and year % 100 != 0) or (year %400 == 0):
        print(f"{year} is leap year: ")

    else:
        print(f"{year} is not leap year: ")

else:
    print("Invalid input: ")


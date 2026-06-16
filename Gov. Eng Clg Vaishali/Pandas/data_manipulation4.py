'''
Data Manipulation means working with raw data to make it usable, meaningful, and ready for analysis:


1. Loading Data
2. Cleaning Data
3. Selecting required Data
4. Modifying Data
5. Analyzing Data

'''

import pandas as pd

try:
    df = pd.read_excel( "Pandas/Employee_Data.xlsx" )

except FileNotFoundError:
    print("File not found: \n\n")

except PermissionError:
    print("File is already open in another program: \n\n")

except Exception as e:
    print("An unexpected error Occurred: \n")
    print( e )


# SELECTING REQUIRED DATA
# Select only Name, Deparrment, Experiance year:

required_data = df[ ['Name', 'Department', 'Experience_Years'] ]
print( required_data )


# Select employess with Experience_Years more than '3'.
required_data = df[df.Experience_Years > 3]
print( required_data )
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


# WAPP to filer employee data from excell file and display employee having salary greater than 90,000

height_salary = df[ df["Salary"] > 90000 ] 
print( height_salary[["Employee_ID", "Salary"]],   end="\n\n\n" )

# WAPP to filer employee data from excell file and display sales department employee 
# salary having more than 60k.

print(df[df.Department == "Sales"][df.Salary > 60000])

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


# Create different sheet, Department wise:
# 'with' ensure the file is saved and closed properly
with pd.ExcelWriter("Pandas/department_wise_Data.xlsx", engine="openpyxl") as writer:

    for department, data in df.groupby( "Department" ):

        data.to_excel( writer, sheet_name=department, index=False)
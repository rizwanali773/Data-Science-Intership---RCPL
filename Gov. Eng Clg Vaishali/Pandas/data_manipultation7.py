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
# print( height_salary[["Employee_ID", "Salary"]],   end="\n\n\n" )

# WAPP to filer employee data from excell file and display sales department employee 
# salary having more than 60k.


df["Bonus"] = df["Salary"] * 0.10   # 10% bonus
df["Total_Package"] = df["Salary"] + df["Bonus"]


df["Level"] = df["Salary"].apply(

    lambda x: "High" if x>80000 else "Medium" if x>50000 else "Low"
)

required = df[ ["Name", "Department", "Salary", "Bonus", "Level"] ]

# Export cleaned & modified data set

df.to_excel( "Pandas/New_data_Set.xlsx", index = False)

print("Data processing completed and file saved.")
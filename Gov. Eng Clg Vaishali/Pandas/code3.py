import pandas as pd

try:
    df = pd.read_excel("Pandas/Employee_Data.xlsx")
    print(df)   # Print the entire DataFrame

except FileNotFoundError:
    print("❌ File not found. Please check the file path.")

except PermissionError:
    print("⚠️ File is already open in another program. Please close it and try again.")

except Exception as e:
    print("❗ An unexpected error occurred:")
    print(e)

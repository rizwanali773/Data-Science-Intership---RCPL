
import pandas as pd

df = pd.read_excel( "Pandas/Employee_Data.xlsx" )

print( df , end="\n\n\n")

print( df.head(), end="\n\n\n" )    # Head function return 5 rows from head

print( df.tail() )  # Tail functoin return 5 rows from tail
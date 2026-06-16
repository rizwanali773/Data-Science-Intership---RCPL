import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load Data Set:
df = pd.read_csv("Project/Data_analysis/retail_sales_dataset_5000_rows.csv")


# Clean Data
# Remove Duplicates
df.drop_duplicates( inplace=True )

#Handle Missing Values:
df.dropna( inplace=True )

# Convert date colum in new columns
df["OrderDate"] = pd.to_datetime( df["OrderDate"] )

# Create columns
df["Year"] = df["OrderDate"].dt.year
df["Month"] = df["OrderDate"].dt.month

print("Initial data: ")
# print( df.head() )

# Create Revenue column
df["Revenue"] = df["Quantity"] * df["Price"]

# Save Cleaned file
# df.to_csv("Project/Data_analysis/Output_cleaned.csv", index=False)

# EDA
print("Totale Revenue: ", df["Revenue"].sum() )
print("TOP 5 Products: ")
print( df.groupby("Product")["Revenue"].sum().sort_values( ascending=False ).head() )

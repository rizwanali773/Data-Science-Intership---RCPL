import mysql.connector
import pandas as pd

# Load cleaned data
df = pd.read_csv("output_cleaned.csv")

# Convert OrderDate properly
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# -----------------------------
# Connect to MySQL
# -----------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="project"   # Make sure database exists
)

cursor = conn.cursor()
print("Connected to MySQL")

# -----------------------------
# Create Table
# -----------------------------
create_table_query = """
CREATE TABLE IF NOT EXISTS sales (
    OrderID INT PRIMARY KEY,
    CustomerName VARCHAR(100),
    Product VARCHAR(100),
    Category VARCHAR(100),
    Region VARCHAR(50),
    Quantity INT,
    Price DECIMAL(10,2),
    OrderDate DATE,
    Year INT,
    Month INT,
    Revenue DECIMAL(12,2)
)
"""

cursor.execute(create_table_query)

cursor.execute("TRUNCATE TABLE sales")
print("Old data deleted")

# -----------------------------
# Insert Data
# -----------------------------
insert_query = """
INSERT INTO sales (
    OrderID, CustomerName, Product, Category, Region,
    Quantity, Price, OrderDate, Year, Month, Revenue
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

for _, row in df.iterrows():
    cursor.execute(insert_query, (
        int(row["OrderID"]),
        row["CustomerName"],
        row["Product"],
        row["Category"],
        row["Region"],
        int(row["Quantity"]),
        float(row["Price"]),
        row["OrderDate"].date(),
        int(row["Year"]),
        int(row["Month"]),
        float(row["Revenue"])
    ))

conn.commit()
print("Data Inserted sucessfully: ")

cursor.close()
conn.close()

print("Connection closed.")

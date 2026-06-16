import mysql.connector

try:
    conn = mysql.connector.connect(

        host = "localhost",
        user = "root",
        password = "12345",
        database = "project"
    )

    if conn.is_connected():
        print("Sucessfully connected to MySql: \n")


except E as e:
    print("Error while connecting: \n")


conn.close();
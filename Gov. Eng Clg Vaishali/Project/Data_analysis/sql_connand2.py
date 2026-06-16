import mysql.connector

def create_connection():
    conn = mysql.connector.connect(

        host = "localhost",
        user = "root",
        password = "12345",
        database = "project"
    )

    if conn.is_connected():
        print("Sucessfully connected to MySql: \n")
    
    return conn

def func():
    conn = create_connection();
    cursor = conn.cursor()

    # Crate table:
    create_table = """
        CREATE TABLE demo(
            ID INT PRIMARY KEY,
            Name VARCHAR(100)
        )
    """

    cursor.execute( create_table )
    conn.commit()
    
    conn.close()
    cursor.close()


func()

import mysql.connector

def get_connection():

    con = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="root",
        database="attendance_db"
    )

    return con
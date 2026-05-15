import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="shubham123",
    database="inventory_db"
)

cursor = conn.cursor()

print("✅ MySQL Connected Successfully")
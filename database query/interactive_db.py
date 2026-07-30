import sqlite3

print("Welcome to class List Entering")
print("............")
matric_number = input("Enter your matric number: ")
first_name = input("Enter your First Nmame: ")
last_name = input("Enter your Last Name: ")

with sqlite3.connect("my_class.db") as connection:
    cursor = connection.cursor()

    cursor.execute("""
CREATE TABLE IF NOT EXISTS
students(
    id INTEGER PRIMARY KEY,
    matric_number TEXT KEY,
    first_name TEXT,
    last_name TEXT
)
""")

    sql ="""
    INSERT INTO students(matric_number, first_name, last_name)
    VALUES (?, ?, ?)
    """

    cursor.execute(sql, (matric_number, first_name, last_name))
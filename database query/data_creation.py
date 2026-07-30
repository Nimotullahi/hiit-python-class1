import sqlite3 

connection = sqlite3.connect("testing.db")

cursor = connection.cursor()

#creating the table
cursor.execute("""
CREATE TABLE IF NOT EXISTS 
    students(
    id INTEGER PRIMARY KEY,
    matric_number TEXT UNIQUE,
    first_name TEXT,
    last_name TEXT
    )
""")

# putting values into the table

query = """
INSERT INTO students(matric_number, first_name, last_name)
    VALUES (?,?,?)
"""
cursor.execute(query, (1234567, "Qudud", "AdeQudud"))
cursor.execute(query, (1345682, "Adefola", "Fola"))



connection.commit()
cursor.close()
connection.close()
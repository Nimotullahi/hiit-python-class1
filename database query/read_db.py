import sqlite3

with sqlite3.connect("testing.db") as connection:
    cursor = connection.cursor()

    sql = """SELECT * FROM students"""

    cursor.execute(sql)
    rows = cursor.fetchall()

    for row in rows:
        student_id = row[0]
        matric_number = row[1]
        first_name = row[2]
        last_name = row[3]

        print(f"""
ID: {student_id}
MATRIC NUMBER: {matric_number}
FIRST NAME: {first_name}
LAST NAME: {last_name}
""")

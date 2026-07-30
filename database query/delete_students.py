import sqlite3

with sqlite3.connect("testing.db") as connection:
    cursor = connection.cursor()
    sql = """
DELETE FROM students
WHERE =?
"""

    cursor.execute(sql, (1,))

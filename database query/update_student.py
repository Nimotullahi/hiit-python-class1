import sqlite3

with sqlite3.connect("testing.db") as connection:
    cursor = connection.cursor()
    sql = """
UPDATE students
SET first_name = ?, last_name = ? 
WHERE id = ?
"""
    cursor.execute(sql, ("pelumi","Sola", 2))
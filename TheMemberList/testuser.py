import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("INSERT INTO Users (email) VALUES (?)", ("test@example.com",))

conn.commit()
conn.close()
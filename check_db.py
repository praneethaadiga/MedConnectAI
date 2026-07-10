import sqlite3
import os

db_path = os.path.join("database", "medconnect.db")

conn = sqlite3.connect(db_path)

cur = conn.cursor()

print("PATIENT USERS")
cur.execute("SELECT id,email,role FROM users WHERE role='patient'")
print(cur.fetchall())

print("\nDOCTOR USERS")
cur.execute("SELECT id,email,role FROM users WHERE role='doctor'")
print(cur.fetchall())

conn.close()
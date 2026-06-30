import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Delete all appointments
cursor.execute("DELETE FROM appointments")

# Delete all records
cursor.execute("DELETE FROM records")

conn.commit()
conn.close()

print("Database cleared successfully!")
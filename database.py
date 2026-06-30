import sqlite3

conn = sqlite3.connect("database.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    phone TEXT,
    village TEXT,
    date TEXT,
    symptoms TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS records(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient TEXT,
    disease TEXT,
    prescription TEXT,
    date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS medicines(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine TEXT,
    stock INTEGER
)
""")

cursor.execute("INSERT INTO medicines (medicine, stock) VALUES ('Paracetamol', 50)")
cursor.execute("INSERT INTO medicines (medicine, stock) VALUES ('Crocin', 0)")
cursor.execute("INSERT INTO medicines (medicine, stock) VALUES ('Amoxicillin', 20)")
cursor.execute("INSERT INTO medicines (medicine, stock) VALUES ('ORS', 100)")

conn.commit()
conn.close()

print("Database Created Successfully!")
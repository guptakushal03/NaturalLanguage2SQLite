import sqlite3

db_filename = "students.db"

students_data = [
    ("Alice Smith", 101),
    ("Bob Johnson", 102),
    ("Carol Davis", 103),
    ("David Evans", 104),
    ("Eva Adams", 105),
    ("Frank Miller", 106),
    ("Grace Lee", 107),
    ("Henry Wilson", 108),
    ("Ivy Brown", 109),
    ("Jack Moore", 110)
]

conn = sqlite3.connect(db_filename)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    rollnumber INTEGER
)
''')

cursor.executemany('INSERT INTO students (name, rollnumber) VALUES (?, ?)', students_data)

conn.commit()
conn.close()

print(f"Database '{db_filename}' created successfully.")

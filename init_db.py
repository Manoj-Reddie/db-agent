import sqlite3

conn = sqlite3.connect("demo.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    age INTEGER
)
""")

cur.executemany(
    "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
    [
        ("Alice", "alice@test.com", 24),
        ("Bob", "bob@test.com", 31),
        ("Charlie", "charlie@test.com", 29),
        ("David", "david@test.com", 35),
        ("Eve", "eve@test.com", 22)
    ]
)

conn.commit()
conn.close()

print("demo.db created")

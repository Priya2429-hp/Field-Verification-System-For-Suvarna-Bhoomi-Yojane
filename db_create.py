import sqlite3

conn = sqlite3.connect("sby.db")
c = conn.cursor()

c.execute("""
CREATE TABLE farmers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    village TEXT,
    land REAL,
    crop_before TEXT,
    crop_after TEXT,
    verification TEXT,
    incentive TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")

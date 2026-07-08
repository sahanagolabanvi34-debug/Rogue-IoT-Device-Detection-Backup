import sqlite3

conn = sqlite3.connect("devices.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS authorized_devices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_name TEXT,
    mac_address TEXT UNIQUE,
    owner TEXT
)
""")

conn.commit()
conn.close()

print("Database and table created successfully!")
import sqlite3

mac = input("Enter MAC Address: ")

conn = sqlite3.connect("devices.db")
cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM authorized_devices WHERE mac_address=?",
    (mac,)
)

device = cursor.fetchone()

if device:
    print("✅ Authorized Device")
else:
    print("⚠ Rogue Device Detected")

conn.close()
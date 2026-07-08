import sqlite3

device_name = input("Enter Device Name: ")
mac = input("Enter MAC Address: ")
owner = input("Enter Owner Name: ")

conn = sqlite3.connect("devices.db")
cursor = conn.cursor()

cursor.execute(
    "INSERT INTO authorized_devices (device_name, mac_address, owner) VALUES (?, ?, ?)",
    (device_name, mac, owner)
)

conn.commit()
conn.close()

print("Device added successfully!")
import sqlite3
import nmap

nm = nmap.PortScanner()

network = "10.140.253.0/24"

nm.scan(hosts=network, arguments='-sn')

conn = sqlite3.connect("devices.db")
cursor = conn.cursor()

print("\nConnected Devices:\n")

for host in nm.all_hosts():

    mac = "Not Found"

    if 'mac' in nm[host]['addresses']:
        mac = nm[host]['addresses']['mac']

    print("IP:", host)
    print("MAC:", mac)

    if mac != "Not Found":

        cursor.execute(
            "SELECT * FROM authorized_devices WHERE mac_address=?",
            (mac,)
        )

        device = cursor.fetchone()

        if device:
            print("Status: ✅ Authorized")
        else:
            print("Status: ⚠ Rogue Device")

    else:
        print("Status: ⚠ Unknown Device (MAC Not Found)")

    print("----------------------")

conn.close()
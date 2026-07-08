from alert import generate_alert
from behavior import monitor
from logger import save_log
from risk import calculate_risk
import sqlite3
import nmap
import socket
import ipaddress


def get_devices():

    nm = nmap.PortScanner()

    ip = socket.gethostbyname(socket.gethostname())

    network = str(
        ipaddress.ip_network(
            ip + "/24",
            strict=False
        )
    )

    nm.scan(hosts=network, arguments='-sn')

    conn = sqlite3.connect("devices.db")
    cursor = conn.cursor()

    devices = []

    for host in nm.all_hosts():

        mac = "Not Found"

        if 'mac' in nm[host]['addresses']:
            mac = nm[host]['addresses']['mac'].upper().strip()

        if mac == "Not Found":

            status = "Unknown"

        else:

            cursor.execute("""
                SELECT *
                FROM authorized_devices
                WHERE UPPER(mac_address)=?
            """, (mac,))

            device = cursor.fetchone()

            if device:
                status = "Authorized"
            else:
                status = "Rogue"

        if mac != "Not Found":
            behaviour = monitor(mac)
        else:
            behaviour = "Normal"

        risk_score, risk_level = calculate_risk(
            status,
            behaviour,
            mac
        )

        alert = generate_alert(
            host,
            risk_score,
            risk_level
        )

        save_log(
            host,
            mac,
            status,
            behaviour,
            risk_score,
            risk_level
        )

        devices.append({
            "ip": host,
            "mac": mac,
            "status": status,
            "behaviour": behaviour,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "alert": alert
        })

    conn.close()

    return devices
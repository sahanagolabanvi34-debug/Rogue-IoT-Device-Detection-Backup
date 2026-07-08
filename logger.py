import sqlite3
from datetime import datetime


def save_log(ip, mac, status, behaviour, risk_score, risk_level):

    conn = sqlite3.connect("device_logs.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        time TEXT,
        ip TEXT,
        mac TEXT,
        status TEXT,
        behaviour TEXT,
        risk_score INTEGER,
        risk_level TEXT
    )
    """)

    cursor.execute("""
    INSERT INTO logs
    (time, ip, mac, status, behaviour, risk_score, risk_level)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        str(datetime.now()),
        ip,
        mac,
        status,
        behaviour,
        risk_score,
        risk_level
    ))

    conn.commit()
    conn.close()
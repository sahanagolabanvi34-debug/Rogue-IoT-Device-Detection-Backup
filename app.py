from flask import Flask, render_template, Response, request, redirect, url_for
from scanner import get_devices
import sqlite3

app = Flask(__name__)


@app.route('/')
def dashboard():

    devices = get_devices()

    total = len(devices)

    authorized = sum(
        1 for d in devices
        if d["status"] == "Authorized"
    )

    rogue = sum(
        1 for d in devices
        if d["status"] == "Rogue"
    )

    unknown = sum(
        1 for d in devices
        if d["status"] == "Unknown"
    )

    # Load Authorized Device List
    conn = sqlite3.connect("devices.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id,
               device_name,
               mac_address,
               owner
        FROM authorized_devices
    """)

    authorized_list = cursor.fetchall()

    conn.close()

    return render_template(
        'dashboard.html',
        devices=devices,
        total=total,
        authorized=authorized,
        rogue=rogue,
        unknown=unknown,
        authorized_list=authorized_list
    )


# ===========================
# ADD AUTHORIZED DEVICE
# ===========================
@app.route('/add_device', methods=['POST'])
def add_device():

    device_name = request.form['device_name']
    mac_address = request.form['mac_address'].upper().strip()
    owner = request.form['owner']

    conn = sqlite3.connect("devices.db")
    cursor = conn.cursor()

    # Check duplicate MAC
    cursor.execute(
        "SELECT * FROM authorized_devices WHERE mac_address=?",
        (mac_address,)
    )

    existing = cursor.fetchone()

    if existing:
        conn.close()
        return """
        <script>
        alert('⚠ Device already exists!');
        window.location.href='/';
        </script>
        """

    cursor.execute("""
        INSERT INTO authorized_devices
        (device_name, mac_address, owner)
        VALUES (?, ?, ?)
    """, (device_name, mac_address, owner))

    conn.commit()
    conn.close()

    return """
    <script>
    alert('✅ Device Added Successfully!');
    window.location.href='/';
    </script>
    """
@app.route('/delete_device/<int:id>')
def delete_device(id):

    conn = sqlite3.connect("devices.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM authorized_devices WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('dashboard'))


@app.route('/logs')
def logs():

    conn = sqlite3.connect("device_logs.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT time,
               ip,
               mac,
               status,
               behaviour,
               risk_score,
               risk_level
        FROM logs
        ORDER BY id DESC
    """)

    logs = cursor.fetchall()

    conn.close()

    return render_template(
        'logs.html',
        logs=logs
    )


@app.route('/download_logs')
def download_logs():

    conn = sqlite3.connect("device_logs.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT time,
               ip,
               mac,
               status,
               behaviour,
               risk_score,
               risk_level
        FROM logs
    """)

    rows = cursor.fetchall()

    conn.close()

    csv_data = "Time,IP,MAC,Status,Behaviour,Risk Score,Risk Level\n"

    for row in rows:
        csv_data += ",".join(map(str, row)) + "\n"

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={
            "Content-Disposition":
            "attachment; filename=device_logs.csv"
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
"""
app.py - Smart Office Dashboard
Flask web frontend for the Smart Office system.
Connects to smart_office.db and provides a live sensor dashboard,
device status panel, and door access control.
"""

import os
import hashlib
import sqlite3
from datetime import datetime
from flask import Flask, render_template, redirect, url_for, request, session, jsonify

app = Flask(__name__)
app.secret_key = "smart_office_secret_2025"

# ── Database path ─────────────────────────────────────────────────────────────
# Looks for the DB one level up (project root), then falls back to current dir
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_candidates = [
    os.path.join(BASE_DIR, "smart_office.db"),
    os.path.join(BASE_DIR, "backend",  "smart_office.db"),
    os.path.join(BASE_DIR, "database", "smart_office.db"),
    os.path.join(BASE_DIR, "smart_office.db"),
]
_existing = [p for p in _candidates if os.path.exists(p)]
DB_PATH = max(_existing, key=os.path.getmtime)

# ── Users (mirrors auth.py) ───────────────────────────────────────────────────
USERS = {
    "admin":  {"password": hashlib.sha256("admin123".encode()).hexdigest(), "role": "admin"},
    "staff1": {"password": hashlib.sha256("staff123".encode()).hexdigest(), "role": "staff"},
    "staff2": {"password": hashlib.sha256("staff456".encode()).hexdigest(), "role": "staff"},
}

# ── Door permissions (mirrors door_access.py) ─────────────────────────────────
DOOR_PERMISSIONS = {
    "main_entrance": ["admin", "staff"],
    "server_room":   ["admin"],
    "office":        ["admin", "staff"],
    "managers_room": ["admin"],
}

# ── DB helpers ────────────────────────────────────────────────────────────────
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def safe_query(conn, sql, params=()):
    """Run a query and return rows; returns [] if the table doesn't exist."""
    try:
        return conn.execute(sql, params).fetchall()
    except sqlite3.OperationalError:
        return []

def safe_query_one(conn, sql, params=()):
    """Run a query and return one row; returns None on any error."""
    try:
        return conn.execute(sql, params).fetchone()
    except sqlite3.OperationalError:
        return None

# ── Routes ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    if "username" not in session:
        return redirect(url_for("login"))
    return redirect(url_for("dashboard"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        hashed   = hashlib.sha256(password.encode()).hexdigest()

        if username in USERS and USERS[username]["password"] == hashed:
            session["username"] = username
            session["role"]     = USERS[username]["role"]
            return redirect(url_for("dashboard"))
        error = "Incorrect username or password."

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    # ── sensors_data + sensors join ───────────────────────────────────────────
    recent_sensor_data = safe_query(conn, """
        SELECT sd.value, sd.timestamp, s.sensor_type, s.location
        FROM sensors_data sd
        LEFT JOIN sensors s ON sd.sensor_id = s.id
        ORDER BY sd.timestamp DESC
        LIMIT 20
    """)

    latest_sensor = safe_query_one(conn, """
        SELECT sd.value, sd.timestamp, s.sensor_type
        FROM sensors_data sd
        LEFT JOIN sensors s ON sd.sensor_id = s.id
        ORDER BY sd.timestamp DESC
        LIMIT 1
    """)

    # ── temperature_readings (from backend schema) ────────────────────────────
    latest_temp = safe_query_one(conn,
        "SELECT room, temperature, timestamp FROM temperature_readings ORDER BY timestamp DESC LIMIT 1")
    temp_history = safe_query(conn,
        "SELECT room, temperature, timestamp FROM temperature_readings ORDER BY timestamp DESC LIMIT 10")

    # ── light_readings ────────────────────────────────────────────────────────
    latest_light = safe_query_one(conn,
        "SELECT room, light_level, timestamp FROM light_readings ORDER BY timestamp DESC LIMIT 1")

    # ── occupancy_readings ────────────────────────────────────────────────────
    latest_occupancy = safe_query_one(conn,
        "SELECT room, occupied, timestamp FROM occupancy_readings ORDER BY timestamp DESC LIMIT 1")

    # ── devices ───────────────────────────────────────────────────────────────
    devices = safe_query(conn, "SELECT * FROM devices")

    # ── automation_logs (note: column typo in DB is 'timastamp') ─────────────
    logs = safe_query(conn,
        "SELECT action, timastamp FROM automation_logs ORDER BY timastamp DESC LIMIT 10")

    conn.close()

    return render_template("dashboard.html",
        username         = session["username"],
        role             = session["role"],
        latest_temp      = latest_temp,
        latest_light     = latest_light,
        latest_occupancy = latest_occupancy,
        latest_sensor    = latest_sensor,
        recent_sensor_data = recent_sensor_data,
        temp_history     = temp_history,
        devices          = devices,
        logs             = logs,
    )


@app.route("/door-access", methods=["GET", "POST"])
def door_access():
    if "username" not in session:
        return redirect(url_for("login"))

    result = None
    if request.method == "POST":
        door     = request.form.get("door", "")
        username = session["username"]
        role     = session["role"]

        if door in DOOR_PERMISSIONS:
            granted = role in DOOR_PERMISSIONS[door]
            result  = {"door": door, "granted": granted, "username": username}

            # Log the access attempt (same as door_access.py)
            log_path = os.path.join(BASE_DIR, "..", "access_log.txt")
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status = "GRANTED" if granted else "DENIED"
            with open(log_path, "a") as f:
                f.write(f"{now} {username} tried to enter {door} - {status}\n")

    return render_template("door_access.html",
        username         = session["username"],
        role             = session["role"],
        door_permissions = DOOR_PERMISSIONS,
        result           = result,
    )


@app.route("/api/live")
def api_live():
    """JSON endpoint — dashboard polls this every 10 s to refresh readings."""
    if "username" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    conn = get_db()

    temp     = safe_query_one(conn, "SELECT temperature, timestamp FROM temperature_readings ORDER BY timestamp DESC LIMIT 1")
    light    = safe_query_one(conn, "SELECT light_level, timestamp  FROM light_readings      ORDER BY timestamp DESC LIMIT 1")
    occupancy= safe_query_one(conn, "SELECT occupied,    timestamp  FROM occupancy_readings  ORDER BY timestamp DESC LIMIT 1")
    sensor   = safe_query_one(conn, "SELECT value, timestamp FROM sensors_data ORDER BY timestamp DESC LIMIT 1")

    conn.close()

    return jsonify({
        "temperature": dict(temp)     if temp     else None,
        "light":       dict(light)    if light    else None,
        "occupancy":   dict(occupancy)if occupancy else None,
        "sensor":      dict(sensor)   if sensor   else None,
        "timestamp":   datetime.now().strftime("%H:%M:%S"),
    })


if __name__ == "__main__":
    print(f"Using database: {os.path.abspath(DB_PATH)}")
    app.run(debug=True, port=5000)

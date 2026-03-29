import sqlite3

DB_NAME = "smart_office.db"

# helper to connect
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    return conn, cursor

def insert_temperature(temp, room="Office 1"):
    conn, cursor = get_connection()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS temperature_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room TEXT,
            temperature REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        INSERT INTO temperature_readings (room, temperature)
        VALUES (?, ?)
    ''', (room, temp))
    conn.commit()
    conn.close()

def insert_light(light, room="Office 1"):
    conn, cursor = get_connection()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS light_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room TEXT,
            light_level REAL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        INSERT INTO light_readings (room, light_level)
        VALUES (?, ?)
    ''', (room, light))
    conn.commit()
    conn.close()

def insert_occupancy(occupied, room="Office 1"):
    conn, cursor = get_connection()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS occupancy_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            room TEXT,
            occupied INTEGER,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        INSERT INTO occupancy_readings (room, occupied)
        VALUES (?, ?)
    ''', (room, int(occupied)))
    conn.commit()
    conn.close()
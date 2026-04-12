import sqlite3

# Connects to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect('smart_office.db')
cursor = conn.cursor()

# Creates a simple table for temperature readings
cursor.execute('''
CREATE TABLE IF NOT EXISTS temperature_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room TEXT,
    temperature REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# Creates a simple table for light readings
cursor.execute('''
CREATE TABLE IF NOT EXISTS light_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room TEXT,
    light_level REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# Creates a simple table for occupancy readings
cursor.execute('''
CREATE TABLE IF NOT EXISTS occupancy_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    room TEXT,
    occupied BOOLEAN,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

conn.commit()
conn.close()

print("Database setup complete!")
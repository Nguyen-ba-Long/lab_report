import sqlite3

# Connects to the database
conn = sqlite3.connect('smart_office.db')
cursor = conn.cursor()

# Template insert for temperature
cursor.execute('''
INSERT INTO temperature_readings (room, temperature)
VALUES (?, ?)
''', ('Office 1', 22.5))

# Template insert for light
cursor.execute('''
INSERT INTO light_readings (room, light_level)
VALUES (?, ?)
''', ('Office 1', 300))

# Template insert for occupancy
cursor.execute('''
INSERT INTO occupancy_readings (room, occupied)
VALUES (?, ?)
''', ('Office 1', True))

conn.commit()
conn.close()

print("Sample data inserted!")
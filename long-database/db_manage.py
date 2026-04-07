#! python
# db_manage.py // this file adds data to an existing data table, and changes are made in real time.

import sqlite3

DB_NAME = "smart_office.db"

def connect():
     return sqlite3.connect(DB_NAME)

def add_sensor(sensor_type, location):
     conn = connect()
     cursor = conn.cursor()  

     cursor.execute(
          "INSERT INTO sensors (sensor_type, location) VALUES (?, ?)",
          (sensor_type, location)
     )

     conn.commit()
     print(f"Added sensor: {sensor_type} in {location}", flush=True)
     conn.close()

def add_devices(name, type, location):
     conn = connect()
     cursor = conn.cursor()

     cursor.execute(
          "INSERT INTO devices (name, type, location) VALUES (?, ?, ?)",
          (name, type, location)
     )
     conn.commit()
     print(f"Added device: {name}, in {location}", flush=True)
     conn.close()

def update_device_status(device_id, status):
     conn = connect()
     cursor = conn.cursor()

     cursor.execute(
          "UPDATE devices SET status = ? WHERE id = ?",
          (status, device_id)
     )
     conn.commit()
     conn.close()

def log_action(device_id, action):
     conn = connect()
     cursor = conn.cursor()

     cursor.execute(
          "INSERT INTO automation_logs (device_id, action) VALUES (?, ?)",
          (device_id, action)
     )
     conn.commit()
     conn.close()
     

def insert_sensor_data(sensor_id, value):

     conn = connect()
     cursor = conn.cursor()

     cursor.execute(
          "INSERT INTO sensor_data (sensor_id, value) VALUES (?, ?)",
          (sensor_id, value)
     )

     conn.commit()
     print(f"Added sensor_data: {sensor_id} with {value}", flush=True)
     conn.close()

def get_latest_data(sensor_id):

     conn = connect()
     cursor = conn.cursor()

     cursor.execute("""
          SELECT value, timestamp
          FROM sensor_data
          WHERE sensor_id = ?
          ORDER BY timestamp DESC
          LIMIT 1
          """,(sensor_id,))
     
     data = cursor.fetchone()
     conn.close()
     return data

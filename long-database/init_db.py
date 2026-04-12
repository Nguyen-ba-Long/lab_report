#! python 
# init_db.py // create a data table for the referenced objects

import sqlite3

def create_schema():
     conn = sqlite3.connect("smart_office.db")
     cursor = conn.cursor()
     conn.execute ("PRAGMA foreign_keys = ON")
# information about tracking sensors.
     cursor.execute("""
     CREATE TABLE IF NOT EXISTS sensors (
          id INTEGER PRIMARY KEY NOT NULL,
          sensor_type TEXT NOT NULL,
          location TEXT NOT NULL
     );
                    """)
     print("Table 'sensors' created successfully.", flush=True)
# this data comes from which sensor and how that sensor changes in real time.
     cursor.execute("""
     CREATE TABLE IF NOT EXISTS sensor_data (
          id INTEGER PRIMARY KEY NOT NULL,
          sensor_id INTEGER NOT NULL,
          value REAL,
          timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (sensor_id) REFERENCES sensors(id)
     );
                    """)
     
     print("Table 'sensor_data created successfully.", flush=True)
# the state of the control devices is related to the measured sensor values.
     cursor.execute("""
     CREATE TABLE IF NOT EXISTS devices (
          id INTEGER PRIMARY KEY NOT NULL,
          name TEXT NOT NULL,
          type TEXT,
          location TEXT,
          status TEXT CHECK(status IN ('ON', 'OFF')) DEFAULT 'OFF'
     );

                    """)
     
     print("Table 'devices' created successfully.", flush=True)
# data on the changing states of devices in real time.
     cursor.execute("""
          CREATE TABLE IF NOT EXISTS "automation_logs" (
          log_id INTEGER PRIMARY KEY NOT NULL,
          device_id INTEGER NOT NULL,
          action TEXT,
          timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (device_id) REFERENCES devices(id)
     );
                    """)
     
     print("Table 'automation_logs' created successfully.", flush=True)

     conn.commit()
     conn.close()
     print("database created successfully", flush=True)
if __name__ == "__main__":
     create_schema()
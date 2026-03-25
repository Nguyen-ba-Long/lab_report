#! python 
# init_db.py // create a data table for the referenced objects

import sqlite3

def create_schema():
     conn = sqlite3.connect("smart_office.db")
     cursor = conn.cursor()
# information about tracking sensors.
     cursor.execute("""
     CREATE TABLE IF NOT EXISTS sensors (
          id INTEGER PRIMARY KEY,
          sensor_type TEXT NOT NULL,
          location TEXT NOT NULL
     );
                    """)
     print("Table 'sensors' created successfully.")
# this data comes from which sensor and how that sensor changes in real time.
     cursor.execute("""
     CREATE TABLE IF NOT EXISTS sensor_data (
          id INTEGER PRIMARY KEY,
          sensor_id INTEGER,
          value REAL,
          timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (sensor_id) REFERENCES sensors(id)
     );
                    """)
     
     print("Table 'sensor_data created successfully.")
# the state of the control devices is related to the measured sensor values.
     cursor.execute("""
     CREATE TABLE IF NOT EXISTS devices (
          id INTEGER PRIMARY KEY,
          name TEXT NOT NULL,
          type TEXT,
          location TEXT,
          status TEXT CHECK(status IN ('ON', 'OFF')) DEFAULT 'OFF'
     );

                    """)
     
     print("Table 'devices' created successfully.")
# data on the changing states of devices in real time.
     cursor.execute("""
          CREATE TABLE IF NOT EXISTS "automation_logs" (
          log_id INTEGER PRIMARY KEY,
          device_id INTEGER,
          action TEXT,
          timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
          FOREIGN KEY (device_id) REFERENCES devices(id)
     );
                    """)
     
     print("Table 'automation_logs' created successfully.")

     conn.commit()
     conn.close()
     print("database created successfully")
if __name__ == "__main__":
     create_schema()
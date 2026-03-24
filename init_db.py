import sqlite3

def create_database():
     print("connecting to database...")
     data_file = sqlite3.connect('smart_office.db')

     cursor = data_file.cursor()

     print("Database connection successful.")
     
     data_file.close()

def create_schema():
     conn = sqlite3.connect("smart_office.db")
     cursor = conn.cursor()

     cursor.execute("""
     CREATE TABLE IF NOT EXISTS sensors (
     id INTEGER PRIMARY KEY,
     sensor_type TEXT NOT NULL,
     location TEXT NOT NULL
     );
                    """)
     print("Table 'sensors' created successfully.")

     cursor.execute("""
     CREATE TABLE IF NOT EXISTS sensors_data (
     id INTEGER PRIMARY KEY,
     sensor_id INTEGER,
     value NUMERIC,
     timestamp NUMERIC DEFAULT CURRENT_TIMESTAMP,
     FOREIGN KEY (sensor_id) REFERENCES sensors (id)
     );
                    """)
     
     print("Table 'sensors_data created successfully.")

     cursor.execute("""
     CREATE TABLE IF NOT EXISTS devices (
     devices_id INTEGER PRIMARY KEY,
     devices_name TEXT,
     status TEXT
     );

                    """)
     
     print("Table 'devices' created successfully.")

     cursor.execute("""
     CREATE TABLE IF NOT EXISTS "automation_logs" (
     log_id INTEGER,
     action TEXT,
     timastamp NUMERIC DEFAULT CURRENT_TIMESTAMP
     );
                    """)
     
     print("Table 'automation_logs' created successfully.")

     conn.commit()
     conn.close()
     print("database created successfully")
if __name__ == "__main__":
     create_database()
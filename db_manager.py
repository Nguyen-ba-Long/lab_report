import sqlite3

def create_database():
     print("connecting to database...")
     data_file = sqlite3.connect('smart_office.db')

     cursor = data_file.cursor()

     print("Database connection successful.")
     
     data_file.close()

if __name__ == "__main__":
     create_database()
import sqlite3

DATABASE = "incidents.db"

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_connection()
    connection.execute(""" CREATE TABLE IF NOT EXISTS incidents(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        incident_date TEXT NOT NULL,
        department TEXT NOT NULL,
        user_role TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT NOT NULL,
        priority TEXT NOT NULL,
        status TEXT DEFAULT 'open',
        assigned_to TEXT,
        resolution TEXT,
        date_resolved TEXT

    )""")
    connection.commit()
    connection.close()

if __name__ == "__main__":
    create_table()
    print("Incident database created successfully!")
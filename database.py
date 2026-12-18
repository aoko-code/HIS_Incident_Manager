import sqlite3
import os

DATABASE = os.environ.get("DATABASE_PATH", "incidents.db")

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
        status TEXT DEFAULT 'Open',
        assigned_to TEXT,
        resolution TEXT,
        date_resolved TEXT

    )""")
    connection.commit()
    connection.close()

def insert_sample_data():
    connection =get_connection()

    count = connection.execute("SELECT COUNT(*) FROM incidents").fetchone()[0]
    if count == 0:
        sample_incidents = [
            (
                "2026-12-10 08:30:00",
                "Reception",
                "Receptionist",
                "System Error",
                "Patient registration page fails to load.",
                "High",
                "Open"
            ),
            (
                "2026-12-11 10:15:00",
                "Pharmacy",
                "Pharmacist",
                "Access Issue",
                "Unable to access prescription module.",
                "Critical",
                "In Progress"
            ),
            (
                "2026-12-12 14:00:00",
                "Laboratory",
                "Lab Technician",
                "Performance Issue",
                "Laboratory results page loads slowly.",
                "Medium",
                "Resolved"
            ),
        ]
        connection.executemany("""INSERT INTO incidents (incident_date, department, user_role, category, description, priority, status)
        VALUES(?, ?, ?, ?, ?, ?, ?)""", sample_incidents)
        connection.commit()
    connection.close()

if __name__ == "__main__":
    create_table()
    print("Incident database created successfully!")
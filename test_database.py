from database import get_connection
connection = get_connection()
result = connection.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = result.fetchall()
for table in tables:
    print(table["name"])
connection.close()
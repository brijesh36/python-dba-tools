import pyodbc

# Update these values to match your SQL Server environment
SERVER = "localhost"
DATABASE = "master"
USERNAME = "sa"
PASSWORD = "Adl@4321"
DRIVER = "{ODBC Driver 18 for SQL Server}"

conn_str = (
    f"DRIVER={DRIVER};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"UID={USERNAME};"
    f"PWD={PASSWORD};"
    f"TrustServerCertificate=yes;"
)

try:
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()

    cursor.execute("SELECT @@SERVERNAME AS ServerName, DB_NAME() AS DatabaseName")
    row = cursor.fetchone()

    if row:
        print(f"Server: {row[0]}")
        print(f"Database: {row[1]}")
    else:
        print("No data returned.")

except pyodbc.Error as e:
    print(f"Connection failed: {e}")

finally:
    if 'conn' in locals():
        conn.close()

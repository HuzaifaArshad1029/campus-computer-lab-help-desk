import csv
import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
csv_file = folder / "devices_clean.csv"
database_file = folder / "campus_helpdesk.db"

connection = sqlite3.connect(database_file)
cursor = connection.cursor()

cursor.execute("DROP TABLE IF EXISTS devices")
cursor.execute("""
    CREATE TABLE devices (
        device_id TEXT PRIMARY KEY,
        device_type TEXT NOT NULL,
        status TEXT NOT NULL,
        assigned_to TEXT NOT NULL
    )
""")

with open(csv_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT INTO devices (device_id, device_type, status, assigned_to) VALUES (?, ?, ?, ?)",
            (row["device_id"], row["device_type"], row["status"], row["assigned_to"])
        )

connection.commit()
print("Database created successfully:", database_file.name)
print("Records imported:", cursor.execute("SELECT COUNT(*) FROM devices").fetchone()[0])
connection.close()

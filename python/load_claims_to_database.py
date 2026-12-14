import csv
import sqlite3
from pathlib import Path

# Define file paths
BASE_DIR = Path(__file__).resolve().parents[1]

CSV_FILE = BASE_DIR / "data" / "processed" / "healthcare_claims_remediated.csv"
SQL_FILE = BASE_DIR / "sql" / "01_create_tables.sql"
DB_FILE = BASE_DIR / "data" / "healthcare_claims.db"

# Read accepted claims
with open(CSV_FILE, "r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    columns = next(reader)
    records = [
        [value if value.strip() else None for value in row]
        for row in reader
    ]

# Connect to SQLite database
connection = sqlite3.connect(DB_FILE)

try:
    # Create healthcare claims table
    connection.executescript(SQL_FILE.read_text(encoding="utf-8"))

    placeholders = ", ".join(["?"] * len(columns))
    column_names = ", ".join(columns)

    # Load records into the database
    with connection:
        connection.execute("DELETE FROM healthcare_claims")

        connection.executemany(
            f"INSERT INTO healthcare_claims ({column_names}) VALUES ({placeholders})",
            records
        )

        count = connection.execute(
            "SELECT COUNT(*) FROM healthcare_claims"
        ).fetchone()[0]

        if count != len(records):
            raise ValueError("Record count mismatch")

    # Display loading results
    print("HEALTHCARE CLAIMS DATABASE LOAD")
    print("-" * 45)
    print("CSV records:", len(records))
    print("Database records:", count)
    print("Record reconciliation: PASS")
    print("Database loading completed successfully.")

finally:
    connection.close()
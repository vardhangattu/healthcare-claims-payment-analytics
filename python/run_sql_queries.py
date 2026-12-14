import sqlite3
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DB_FILE = BASE_DIR / "data" / "healthcare_claims.db"
SQL_FILE = BASE_DIR / "sql" / "05_advanced_claims_analysis.sql"

# Verify database exists
if not DB_FILE.exists():
    raise FileNotFoundError("Database file not found.")

# Connect to SQLite database
connection = sqlite3.connect(DB_FILE)

try:
    # Read SQL queries
    sql_content = SQL_FILE.read_text(encoding="utf-8")

    queries = sql_content.split(";")

    print("HEALTHCARE ADVANCED CLAIMS ANALYSIS")
    print("=" * 50)

    # Execute each SQL query
    for number, query in enumerate(queries, start=1):
        if not query.strip():
            continue

        print(f"\nQuery {number}")
        print("-" * 50)

        cursor = connection.execute(query)

        # Display column names
        columns = [column[0] for column in cursor.description]
        print(" | ".join(columns))

        # Display query results
        for row in cursor.fetchall():
            print(" | ".join(str(value) for value in row))

    print("\nSQL exploration completed successfully.")

finally:
    connection.close()
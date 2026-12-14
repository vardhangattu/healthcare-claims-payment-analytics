
import csv
from pathlib import Path

# Define input and output paths
BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data" / "raw" / "healthcare_claims_raw.csv"

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "healthcare_claims_cleaned.csv"

# Read raw claims data
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames
    records = list(reader)

# Remove duplicate claim IDs
seen_claims = set()
cleaned_records = []
duplicates = 0

for record in records:
    claim_id = record["claim_id"]

    if claim_id in seen_claims:
        duplicates += 1
        continue

    seen_claims.add(claim_id)
    cleaned_records.append(record)

# Save cleaned dataset
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(cleaned_records)

# Display cleaning summary
print("Data cleaning completed successfully.")
print("Original records:", len(records))
print("Duplicates removed:", duplicates)
print("Cleaned records:", len(cleaned_records))
print("Output file:", OUTPUT_FILE)


import csv
from pathlib import Path
from decimal import Decimal, InvalidOperation

# Define file locations
BASE_DIR = Path(__file__).resolve().parents[1]

INPUT_FILE = BASE_DIR / "data" / "processed" / "healthcare_claims_cleaned.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "healthcare_claims_remediated.csv"
REJECTED_FILE = BASE_DIR / "data" / "processed" / "healthcare_claims_exceptions.csv"

# Load cleaned claims
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    records = list(reader)
    columns = reader.fieldnames

valid_records = []
rejected_records = []

# Review each claim
for record in records:
    reasons = []

    # Check mandatory identifiers
    for field in ["claim_id", "member_id", "provider_id"]:
        if not record[field].strip():
            reasons.append(f"Missing {field}")

    # Validate financial amounts
    for field in ["billed_amount", "allowed_amount", "paid_amount"]:
        value = record[field].strip()

        if not value:
            if field == "paid_amount" and record["claim_status"] == "Pending":
                continue
            if field == "allowed_amount" and record["claim_status"] in ("Pending", "Rejected"):
                continue

            reasons.append(f"Missing {field}")
            continue

        try:
            amount = Decimal(value)

            if not amount.is_finite() or amount < 0:
                reasons.append(f"Invalid {field}")

        except InvalidOperation:
            reasons.append(f"Invalid {field}")

    # Separate records requiring investigation
    if reasons:
        rejected_records.append({
            **record,
            "exception_reason": "; ".join(reasons)
        })
    else:
        valid_records.append(record)

# Save accepted records
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(valid_records)

# Save exception records
with open(REJECTED_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=columns + ["exception_reason"]
    )
    writer.writeheader()
    writer.writerows(rejected_records)

# Display remediation summary
print("HEALTHCARE CLAIMS REMEDIATION REPORT")
print("-" * 45)
print("Total input records:", len(records))
print("Accepted records:", len(valid_records))
print("Exception records:", len(rejected_records))
print("Data remediation completed successfully.")

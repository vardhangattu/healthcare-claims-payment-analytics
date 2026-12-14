
import csv
from pathlib import Path
from datetime import date
from collections import Counter

# Define input file location
BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "data" / "processed" / "healthcare_claims_cleaned.csv"

# Load cleaned claims data
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    records = list(csv.DictReader(file))

# Initialize validation counters
issues = Counter()
seen_claims = set()

for record in records:

    # Check missing essential fields
    for field in ["claim_id", "member_id", "provider_id"]:
        if not record[field].strip():
            issues["Missing " + field] += 1

    # Check duplicate claim IDs
    claim_id = record["claim_id"]

    if claim_id in seen_claims:
        issues["Duplicate claims"] += 1

    seen_claims.add(claim_id)

    # Validate member age
    try:
        age = int(record["member_age"])
        if not 0 <= age <= 120:
            issues["Invalid member age"] += 1
    except ValueError:
        issues["Invalid member age"] += 1

    # Validate service and submission dates
    try:
        service = date.fromisoformat(record["service_date"])
        submission = date.fromisoformat(record["submission_date"])

        if submission < service:
            issues["Invalid date sequence"] += 1
    except ValueError:
        issues["Missing or invalid dates"] += 1

    # Validate payment amounts by claim status
    from decimal import Decimal

    status = record["claim_status"]
    amounts = {}

    for field in ["billed_amount", "allowed_amount", "paid_amount"]:
        value = record[field].strip()
        amounts[field] = None

        if not value:
            if field == "allowed_amount" and status in ("Pending", "Rejected"):
                continue
            if field == "paid_amount" and status == "Pending":
                continue

            issues[f"Missing {field}"] += 1
            continue

        try:
            amount = Decimal(value)

            if not amount.is_finite() or amount < 0:
                issues[f"Invalid {field}"] += 1
            else:
                amounts[field] = amount

        except ArithmeticError:
            issues[f"Invalid {field}"] += 1

    billed = amounts["billed_amount"]
    allowed = amounts["allowed_amount"]
    paid = amounts["paid_amount"]

    if allowed is not None and billed is not None:
        if allowed > billed:
            issues["Allowed exceeds billed"] += 1

    if paid is not None:
        if allowed is not None and paid > allowed:
            issues["Paid exceeds allowed"] += 1

        if allowed is None and paid > 0:
            issues["Payment without allowed amount"] += 1

        if status == "Denied" and paid > 0:
            issues["Denied claims with payment"] += 1
# Display validation results
print("\nHEALTHCARE CLAIMS DATA QUALITY REPORT")
print("-" * 45)
print("Total records validated:", len(records))

if issues:
    for issue, count in issues.items():
        print(f"{issue}: {count}")
else:
    print("No data quality issues detected.")

print("Total issues identified:", sum(issues.values()))
print("Data validation completed.")
# Save data quality report
REPORT_FILE = BASE_DIR / "documentation" / "data_quality_report.txt"

with open(REPORT_FILE, "w", encoding="utf-8") as file:
    file.write("HEALTHCARE CLAIMS DATA QUALITY REPORT\n")
    file.write(f"Total records: {len(records)}\n")

    for issue, count in issues.items():
        file.write(f"{issue}: {count}\n")

    file.write(f"Total issues: {sum(issues.values())}\n")

print("Validation report saved successfully.")
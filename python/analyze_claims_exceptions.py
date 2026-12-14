import csv
from pathlib import Path
from collections import Counter

# Define file path
BASE_DIR = Path(__file__).resolve().parents[1]

EXCEPTION_FILE = (
    BASE_DIR / "data" / "processed"
    / "healthcare_claims_exceptions.csv"
)

# Read exception records
with open(EXCEPTION_FILE, "r", encoding="utf-8") as file:
    claims = list(csv.DictReader(file))

# Analyze claim statuses
status_counts = Counter(
    claim["claim_status"] for claim in claims
)

# Analyze exception reasons
reason_counts = Counter(
    claim["exception_reason"] for claim in claims
)

# Display analysis results
print("CLAIMS EXCEPTION ANALYSIS")
print("-" * 40)

print(f"Total exception claims: {len(claims)}")

print("\nExceptions by Claim Status:")
for status, count in status_counts.most_common():
    print(f"{status}: {count}")

print("\nExceptions by Reason:")
for reason, count in reason_counts.most_common():
    print(f"{reason}: {count}")
    # Analyze exception reasons by claim status
status_reason_counts = Counter(
    (claim["claim_status"], claim["exception_reason"])
    for claim in claims
)

print("\nExceptions by Status and Reason:")

for (status, reason), count in sorted(
    status_reason_counts.items()
):
    print(f"{status} | {reason}: {count}")
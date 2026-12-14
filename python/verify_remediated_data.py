
import csv
from pathlib import Path
from collections import Counter
from decimal import Decimal

# Define file locations
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

# Load datasets
def load_data(filename):
    with open(DATA_DIR / filename, encoding="utf-8") as file:
        return list(csv.DictReader(file))

original = load_data("healthcare_claims_cleaned.csv")
accepted = load_data("healthcare_claims_remediated.csv")
exceptions = load_data("healthcare_claims_exceptions.csv")

issues = Counter()
seen_claims = set()

# Verify accepted claims
for record in accepted:

    claim_id = record["claim_id"]

    # Check duplicate claims
    if claim_id in seen_claims:
        issues["Duplicate claims"] += 1

    seen_claims.add(claim_id)

    # Check mandatory identifiers
    for field in ["claim_id", "member_id", "provider_id"]:
        if not record[field].strip():
            issues[f"Missing {field}"] += 1

       # Check payment consistency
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

# Verify record reconciliation
original_ids = Counter(r["claim_id"] for r in original)
output_ids = Counter(
    r["claim_id"] for r in accepted + exceptions
)

reconciled = original_ids == output_ids

# Review pending claims in exception dataset
pending_exceptions = sum(
    r["claim_status"] == "Pending" for r in exceptions
)

# Display verification results
print("FINAL DATA QUALITY VERIFICATION")
print("-" * 45)
print("Input records:", len(original))
print("Accepted records:", len(accepted))
print("Exception records:", len(exceptions))
print("Record reconciliation:", "PASS" if reconciled else "FAIL")
print("Pending claims in exceptions:", pending_exceptions)

for issue, count in issues.items():
    print(f"{issue}: {count}")

print("Remaining issues:", sum(issues.values()))

if not issues and reconciled:
    print("Accepted dataset passed verification checks.")
else:
    print("Further investigation required.")

print("Verification completed.")

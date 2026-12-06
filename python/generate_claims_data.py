import csv
import random
from datetime import date, timedelta
from pathlib import Path

# Configuration for reproducible synthetic data
random.seed(42)
NUM_CLAIMS = 50000
NUM_MEMBERS = 10000
NUM_PROVIDERS = 500

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "healthcare_claims_raw.csv"

# Healthcare reference values
specialties = [
    "Cardiology", "Internal Medicine", "Orthopedics",
    "Family Medicine", "Endocrinology", "Radiology"
]

diagnosis_codes = [
    "E11.9", "I10", "J45.909", "M54.50",
    "E78.5", "J06.9", "R51.9"
]

procedure_codes = [
    "99213", "99214", "99203",
    "80053", "85025", "93000"
]

denial_reasons = [
    "Eligibility", "Prior Authorization",
    "Duplicate Claim", "Coding Error",
    "Timely Filing", "Non-Covered Service",
    "Medical Necessity"
]

rejection_reasons = [
    "Missing Information",
    "Invalid Member ID",
    "Invalid Claim Format"
]

states = ["TX", "CA", "NY", "FL", "IL", "OH"]

# Generate consistent member information
members = {}

for i in range(1, NUM_MEMBERS + 1):
    members[f"MEM{i:05d}"] = {
        "age": random.randint(18, 85),
        "gender": random.choice(["Male", "Female"]),
        "plan": random.choice(["HMO", "PPO", "EPO", "POS"])
    }

# Generate consistent provider information
providers = {}

for i in range(1, NUM_PROVIDERS + 1):
    providers[f"PRV{i:04d}"] = {
        "specialty": random.choice(specialties),
        "state": random.choice(states)
    }

member_ids = list(members)
provider_ids = list(providers)

# Define dataset columns
columns = [
    "claim_id", "member_id", "provider_id",
    "provider_specialty", "member_age", "member_gender",
    "plan_type", "service_date", "submission_date",
    "adjudication_date", "payment_date", "diagnosis_code",
    "procedure_code", "claim_type", "service_category",
    "billed_amount", "allowed_amount", "paid_amount",
    "patient_responsibility", "contractual_adjustment",
    "claim_status", "denial_reason", "rejection_reason",
    "state"
]

claims = []

# Generate synthetic healthcare claims
for i in range(1, NUM_CLAIMS + 1):

    member_id = random.choice(member_ids)
    provider_id = random.choice(provider_ids)

    member = members[member_id]
    provider = providers[provider_id]

    service_date = date(2025, 1, 1) + timedelta(
        days=random.randint(0, 364)
    )

    submission_date = service_date + timedelta(
        days=random.randint(1, 15)
    )

    claim_status = random.choices(
        ["Paid", "Denied", "Pending", "Rejected"],
        weights=[82, 8, 6, 4],
        k=1
    )[0]

    billed_amount = round(random.uniform(100, 15000), 2)

    allowed_amount = None
    paid_amount = 0.0
    patient_responsibility = None
    contractual_adjustment = None

    adjudication_date = None
    payment_date = None
    denial_reason = ""
    rejection_reason = ""

    # Apply simplified claim adjudication rules
    if claim_status == "Paid":

        allowed_amount = round(
            billed_amount * random.uniform(0.60, 0.90), 2
        )

        patient_responsibility = round(
            allowed_amount * random.uniform(0.05, 0.20), 2
        )

        paid_amount = round(
            allowed_amount - patient_responsibility, 2
        )

        contractual_adjustment = round(
            billed_amount - allowed_amount, 2
        )

        adjudication_date = submission_date + timedelta(
            days=random.randint(1, 15)
        )

        payment_date = adjudication_date + timedelta(
            days=random.randint(1, 10)
        )

    elif claim_status == "Denied":

        allowed_amount = 0.0
        denial_reason = random.choice(denial_reasons)

        adjudication_date = submission_date + timedelta(
            days=random.randint(1, 15)
        )

    elif claim_status == "Rejected":

        rejection_reason = random.choice(rejection_reasons)

    service_category = random.choice([
        "Inpatient", "Outpatient", "Emergency",
        "Preventive", "Laboratory"
    ])

    claim_type = (
        "Institutional"
        if service_category == "Inpatient"
        else random.choice(["Professional", "Institutional"])
    )

    claim = {
        "claim_id": f"CLM{i:07d}",
        "member_id": member_id,
        "provider_id": provider_id,
        "provider_specialty": provider["specialty"],
        "member_age": member["age"],
        "member_gender": member["gender"],
        "plan_type": member["plan"],
        "service_date": service_date,
        "submission_date": submission_date,
        "adjudication_date": adjudication_date,
        "payment_date": payment_date,
        "diagnosis_code": random.choice(diagnosis_codes),
        "procedure_code": random.choice(procedure_codes),
        "claim_type": claim_type,
        "service_category": service_category,
        "billed_amount": billed_amount,
        "allowed_amount": allowed_amount,
        "paid_amount": paid_amount,
        "patient_responsibility": patient_responsibility,
        "contractual_adjustment": contractual_adjustment,
        "claim_status": claim_status,
        "denial_reason": denial_reason,
        "rejection_reason": rejection_reason,
        "state": provider["state"]
    }

    claims.append(claim)

# Introduce controlled data quality errors
# These records will be identified during validation

error_indices = random.sample(range(NUM_CLAIMS), 400)

for index in error_indices[:100]:
    claims[index]["member_id"] = ""

for index in error_indices[100:200]:
    claims[index]["provider_id"] = ""

for index in error_indices[200:300]:
    claims[index]["billed_amount"] = -100.00

for index in error_indices[300:400]:
    claims[index]["claim_status"] = "Invalid"

# Introduce 100 duplicate claim records
duplicate_indices = random.sample(range(NUM_CLAIMS), 100)

for index in duplicate_indices:
    claims.append(claims[index].copy())

# Export synthetic claims to CSV
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(claims)

print("Healthcare claims dataset generated successfully.")
print(f"Total records: {len(claims)}")
print(f"Total columns: {len(columns)}")
print(f"Output file: {OUTPUT_FILE}")

-- Healthcare claims table

CREATE TABLE IF NOT EXISTS healthcare_claims (
    claim_id VARCHAR(20) PRIMARY KEY,
    member_id VARCHAR(20) NOT NULL,
    provider_id VARCHAR(20) NOT NULL,
    provider_specialty VARCHAR(100),
    member_age INTEGER,
    member_gender VARCHAR(20),
    plan_type VARCHAR(20),
    service_date DATE,
    submission_date DATE,
    adjudication_date DATE,
    payment_date DATE,
    diagnosis_code VARCHAR(20),
    procedure_code VARCHAR(20),
    claim_type VARCHAR(50),
    service_category VARCHAR(100),
    billed_amount DECIMAL(12,2) NOT NULL,
    allowed_amount DECIMAL(12,2),
    paid_amount DECIMAL(12,2),
    patient_responsibility DECIMAL(12,2),
    contractual_adjustment DECIMAL(12,2),
    claim_status VARCHAR(30),
    denial_reason VARCHAR(200),
    rejection_reason VARCHAR(200),
    state VARCHAR(50)
);
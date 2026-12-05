# Healthcare Claims Data Dictionary

## 1. Overview

This document defines the dataset structure, field descriptions, data types, financial business rules, and validation requirements for the Healthcare Claims & Payment Analytics project.

## 2. Dataset Structure

| Column Name | Data Type | Description | Example |
|---|---|---|---|
| claim_id | String | Unique claim identifier | CLM10001 |
| member_id | String | Insurance member identifier | MEM1001 |
| provider_id | String | Healthcare provider identifier | PRV101 |
| provider_specialty | String | Provider specialty | Cardiology |
| member_age | Integer | Member age at service | 45 |
| member_gender | String | Synthetic demographic category | Female |
| plan_type | String | Insurance plan category | PPO |
| service_date | Date | Date of medical service | 2026-01-15 |
| submission_date | Date | Date claim was submitted | 2026-01-18 |
| adjudication_date | Date | Date claim determination was completed | 2026-01-22 |
| payment_date | Date | Date payment was issued | 2026-01-25 |
| diagnosis_code | String | ICD-10-CM diagnosis code | E11.9 |
| procedure_code | String | CPT or HCPCS procedure code | 99213 |
| claim_type | String | Healthcare claim category | Professional |
| service_category | String | Medical service category | Outpatient |
| billed_amount | Decimal | Provider charges | 1000.00 |
| allowed_amount | Decimal | Payer-recognized amount | 800.00 |
| paid_amount | Decimal | Insurance payment | 700.00 |
| patient_responsibility | Decimal | Member financial responsibility | 100.00 |
| contractual_adjustment | Decimal | Contractual reduction in charges | 200.00 |
| claim_status | String | Current claim status | Paid |
| denial_reason | String | Reason for denial | Prior Authorization |
| rejection_reason | String | Reason for rejection | Missing Information |
| state | String | State where service was provided | TX |

## 3. Accepted Values

### Claim Status

- Paid
- Denied
- Pending
- Rejected

### Plan Type

- HMO
- PPO
- EPO
- POS

### Claim Type

- Professional
- Institutional

### Service Category

- Inpatient
- Outpatient
- Emergency
- Preventive
- Laboratory

### Denial Reasons

- Eligibility
- Prior Authorization
- Duplicate Claim
- Coding Error
- Timely Filing
- Non-Covered Service
- Medical Necessity

## 4. Data Validation Rules

| Rule ID | Validation Requirement |
|---|---|
| DQ-001 | Claim ID must not be null. |
| DQ-002 | Claim ID must be unique in the cleaned dataset. |
| DQ-003 | Member ID must not be null. |
| DQ-004 | Provider ID must not be null. |
| DQ-005 | Financial amounts must not be negative. |
| DQ-006 | Allowed amount must not exceed billed amount when populated. |
| DQ-007 | Paid amount must not exceed allowed amount for paid claims. |
| DQ-008 | Submission date must not precede service date. |
| DQ-009 | Adjudication date must not precede submission date. |
| DQ-010 | Payment date must not precede adjudication date. |
| DQ-011 | Claim status must match an accepted value. |
| DQ-012 | Denied claims must contain a denial reason. |
| DQ-013 | Rejected claims must contain a rejection reason. |
| DQ-014 | Denied, rejected, and pending claims must have zero paid amount. |
| DQ-015 | Diagnosis and procedure codes must not be missing in accepted claims. |
| DQ-016 | Paid claims must satisfy financial reconciliation rules. |
| DQ-017 | Paid claims must contain a payment date. |
| DQ-018 | Pending and rejected claims must not contain a final adjudication date. |

## 5. Financial Business Rules

For simplified paid claims:

Contractual Adjustment = Billed Amount - Allowed Amount

Paid Amount = Allowed Amount - Patient Responsibility

Billed Amount = Paid Amount + Patient Responsibility + Contractual Adjustment

Financial values not yet determined may remain null for pending or rejected claims.

## 6. Planned Analytical KPIs

| KPI | Calculation |
|---|---|
| Total Claims | Count of unique claim IDs |
| Total Billed Amount | Sum of billed amounts |
| Total Allowed Amount | Sum of allowed amounts |
| Total Paid Amount | Sum of paid amounts |
| Denied Claims | Count of denied claims |
| Denial Rate | Denied Claims / (Paid Claims + Denied Claims) x 100 |
| Rejection Rate | Rejected Claims / Total Claims x 100 |
| Pending Rate | Pending Claims / Total Claims x 100 |
| Average Paid Amount | Total Paid Amount / Paid Claims |
| Payment Ratio | Sum of Paid Amount / Sum of Billed Amount x 100 for paid claims |
| Average Adjudication Time | Average days between submission and adjudication |
| Average Payment Turnaround | Average days between submission and payment for paid claims |

## 7. Dataset Assumptions

- Each row represents one simplified healthcare claim.
- Each claim contains one representative diagnosis and procedure code.
- All financial amounts are represented in USD.
- The dataset contains synthetic records only.
- No real patient information or PHI is included.
- Controlled data quality errors will be introduced for validation testing.
- Secondary insurance, claim reversals, recoupments, and additional adjustments are excluded from the initial scope.
- Financial and validation rules are simplified for this portfolio project.

## 8. Project Status

Initial data dictionary established.

Dataset generation, Python validation, SQL analysis, and Power BI reporting will be implemented in subsequent development stages.

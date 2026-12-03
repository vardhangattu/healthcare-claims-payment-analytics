# Healthcare Claims Processing Workflow

## 1. Overview

Healthcare claims processing is the process through which healthcare providers submit medical claims to insurance payers for reimbursement of services provided to members.

Understanding the claims lifecycle is essential for analyzing payment trends, claim denials, reimbursement discrepancies, and healthcare utilization.

## 2. Claims Processing Lifecycle

| Stage | Description |
|---|---|
| Patient Encounter | Patient receives healthcare services from a provider. |
| Medical Coding | Diagnosis and procedures are documented using ICD-10, CPT, and HCPCS codes. |
| Claim Submission | Provider submits the claim to the payer, typically through an EDI 837 transaction. |
| Claim Validation | Required fields, formatting, eligibility, and coding are checked. |
| Claim Adjudication | Payer evaluates coverage, benefits, contractual rates, and payment rules. |
| Claim Determination | Claim is approved, denied, or pended for further review. |
| Payment and Remittance | Payment and adjustment information is communicated through EDI 835. |

## 3. Claim Status Categories

| Status | Description |
|---|---|
| Paid | Claim has been adjudicated and payment has been issued. |
| Denied | Claim has been adjudicated but payment is not approved. |
| Pending | Claim requires additional processing or review. |
| Rejected | Claim fails initial submission or validation requirements. |

## 4. Claims Financial Components

| Component | Description |
|---|---|
| Billed Amount | Original amount charged by the provider. |
| Allowed Amount | Amount recognized under the applicable payer agreement or benefit rules. |
| Paid Amount | Amount paid by the insurance payer. |
| Patient Responsibility | Amount owed by the patient through deductible, copayment, or coinsurance. |
| Contractual Adjustment | Difference between billed and allowed amounts in a simplified contracted claim. |

### Sample Claim

- Claim ID: CLM10001
- Billed Amount: $1,000
- Allowed Amount: $800
- Patient Responsibility: $100
- Paid Amount: $700
- Contractual Adjustment: $200
- Claim Status: Paid

This example represents a simplified synthetic claim without secondary insurance or additional adjustments.

## 5. Common Claim Denial Reasons

- Member eligibility issues
- Missing prior authorization
- Duplicate claim submission
- Invalid or incompatible medical coding
- Services not covered under the benefit plan
- Timely filing limitations
- Medical necessity requirements

## 6. Healthcare EDI Transactions

| Transaction | Purpose |
|---|---|
| EDI 837 | Healthcare claim submission |
| EDI 835 | Payment and remittance advice |
| EDI 270/271 | Eligibility inquiry and response |
| EDI 276/277 | Claim status inquiry and response |
| EDI 834 | Benefit enrollment and maintenance |

## 7. Analytics Opportunities

The project will focus on the following analytical areas:

- Claims volume and processing trends
- Claim denial rate and denial reasons
- Payment and reimbursement trends
- Provider-level performance
- Financial discrepancies
- Claims data quality and completeness

## 8. Planned Data Quality Checks

- Duplicate claim identifiers
- Missing member or provider identifiers
- Invalid claim status values
- Missing diagnosis or procedure codes
- Inconsistent financial amounts
- Invalid service and payment dates

## 9. Project Scope

The project will simulate healthcare payer claims and payment workflows using synthetic structured data.

Python will be used for data preparation and validation, SQL for analytical queries, and Power BI for interactive reporting.

Direct processing of raw EDI transactions is outside the initial project scope.

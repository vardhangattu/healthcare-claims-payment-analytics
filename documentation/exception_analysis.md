# Healthcare Claims Exception Analysis

## Objective

Identify genuine data quality issues and distinguish
them from valid missing values based on claim status.

## Initial Findings

- Total claims: 50,000
- Initially accepted claims: 44,772
- Initial exception records: 5,228

## Business Rule Refinement

- Missing paid amounts are permitted for pending claims.
- Missing allowed amounts are permitted for pending
  and rejected claims in this synthetic dataset.
- Claim ID, member ID and provider ID are mandatory.
- Financial amounts must be valid and non-negative
  when populated.

## Final Results

| Metric | Count |
|---|---:|
| Total claims | 50,000 |
| Accepted claims | 49,692 |
| Exception records | 308 |
| Missing allowed amount | 8 |
| Invalid billed amount | 100 |
| Missing member ID | 100 |
| Missing provider ID | 100 |

## Exception Handling

Exception records are retained separately for
investigation and source-level correction.
Missing values are not artificially populated.

## Verification Results

- Record reconciliation: PASS
- Accepted record rate: 99.38%
- Exception rate: 0.62%
- Reduction in flagged records: 94.11%
- Remaining issues under implemented verification
  checks: 0

## Conclusion

Status-based validation improved data quality
classification and reduced false-positive exceptions.
The accepted dataset passed the implemented
verification checks for downstream analytics.
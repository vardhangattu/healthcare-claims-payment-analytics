-- 1. Top 10 providers by total payment
SELECT
    provider_id,
    provider_specialty,
    COUNT(*) AS total_claims,
    ROUND(SUM(paid_amount), 2) AS total_paid
FROM healthcare_claims
GROUP BY provider_id, provider_specialty
ORDER BY total_paid DESC
LIMIT 10;

-- 2. Denial reasons and frequency
SELECT
    denial_reason,
    COUNT(*) AS denied_claims
FROM healthcare_claims
WHERE claim_status = 'Denied'
GROUP BY denial_reason
ORDER BY denied_claims DESC;

-- 3. Rejection reasons and frequency
SELECT
    rejection_reason,
    COUNT(*) AS rejected_claims
FROM healthcare_claims
WHERE claim_status = 'Rejected'
GROUP BY rejection_reason
ORDER BY rejected_claims DESC;

-- 4. Denial rate by provider specialty
SELECT
    provider_specialty,
    COUNT(*) AS total_claims,
    SUM(CASE WHEN claim_status = 'Denied'
        THEN 1 ELSE 0 END) AS denied_claims,
    ROUND(100.0 * SUM(CASE
        WHEN claim_status = 'Denied'
        THEN 1 ELSE 0 END) / COUNT(*), 2)
        AS denial_rate
FROM healthcare_claims
GROUP BY provider_specialty
ORDER BY denial_rate DESC;

-- 5. Top 10 high-cost paid claims
SELECT
    claim_id,
    provider_id,
    service_category,
    billed_amount,
    allowed_amount,
    paid_amount
FROM healthcare_claims
WHERE claim_status = 'Paid'
ORDER BY paid_amount DESC
LIMIT 10;

-- 6. Payment analysis by service category
SELECT
    service_category,
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(paid_amount), 2) AS total_paid,
    ROUND(AVG(paid_amount), 2) AS average_payment
FROM healthcare_claims
GROUP BY service_category
ORDER BY total_paid DESC;
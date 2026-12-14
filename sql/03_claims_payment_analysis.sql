-- 1. Overall financial summary
SELECT
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(allowed_amount), 2) AS total_allowed,
    ROUND(SUM(paid_amount), 2) AS total_paid
FROM healthcare_claims;

-- 2. Average payment for paid claims
SELECT
    ROUND(AVG(paid_amount), 2) AS average_payment
FROM healthcare_claims
WHERE claim_status = 'Paid';

-- 3. Claim denial rate
SELECT
    COUNT(*) AS total_claims,
    SUM(CASE WHEN claim_status = 'Denied'
        THEN 1 ELSE 0 END) AS denied_claims,
    ROUND(100.0 * SUM(CASE
        WHEN claim_status = 'Denied'
        THEN 1 ELSE 0 END) / COUNT(*), 2)
        AS denial_rate
FROM healthcare_claims;

-- 4. Claim rejection rate
SELECT
    SUM(CASE WHEN claim_status = 'Rejected'
        THEN 1 ELSE 0 END) AS rejected_claims,
    ROUND(100.0 * SUM(CASE
        WHEN claim_status = 'Rejected'
        THEN 1 ELSE 0 END) / COUNT(*), 2)
        AS rejection_rate
FROM healthcare_claims;

-- 5. Average payment turnaround time
SELECT
    ROUND(AVG(
        JULIANDAY(payment_date) -
        JULIANDAY(submission_date)
    ), 2) AS average_payment_days
FROM healthcare_claims
WHERE claim_status = 'Paid'
AND payment_date IS NOT NULL
AND payment_date >= submission_date;

-- 6. Financial analysis by insurance plan
SELECT
    plan_type,
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(paid_amount), 2) AS total_paid
FROM healthcare_claims
GROUP BY plan_type
ORDER BY total_paid DESC;
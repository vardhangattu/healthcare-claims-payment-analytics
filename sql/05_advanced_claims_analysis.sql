-- 1. Monthly claims and payment trends
SELECT
    strftime('%Y-%m', service_date) AS month,
    COUNT(*) AS total_claims,
    ROUND(SUM(billed_amount), 2) AS total_billed,
    ROUND(SUM(paid_amount), 2) AS total_paid
FROM healthcare_claims
GROUP BY month
ORDER BY month;

-- 2. Provider ranking using window function
WITH provider_payments AS (
    SELECT
        provider_id,
        SUM(paid_amount) AS total_paid
    FROM healthcare_claims
    GROUP BY provider_id
)
SELECT
    provider_id,
    ROUND(total_paid, 2) AS total_paid,
    DENSE_RANK() OVER (
        ORDER BY total_paid DESC
    ) AS provider_rank
FROM provider_payments
LIMIT 10;

-- 3. Average claims processing turnaround time
SELECT
    claim_type,
    ROUND(AVG(
        julianday(adjudication_date) -
        julianday(submission_date)
    ), 2) AS average_processing_days
FROM healthcare_claims
WHERE adjudication_date IS NOT NULL
GROUP BY claim_type;

-- 4. Monthly cumulative payments
WITH monthly_payments AS (
    SELECT
        strftime('%Y-%m', payment_date) AS month,
        SUM(paid_amount) AS total_paid
    FROM healthcare_claims
    WHERE payment_date IS NOT NULL
    GROUP BY month
)
SELECT
    month,
    ROUND(total_paid, 2) AS monthly_payment,
    ROUND(SUM(total_paid) OVER (
        ORDER BY month
        ROWS UNBOUNDED PRECEDING
    ), 2) AS cumulative_payment
FROM monthly_payments
ORDER BY month;
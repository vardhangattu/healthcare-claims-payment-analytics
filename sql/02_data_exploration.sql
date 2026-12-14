-- 1. View sample healthcare claims
SELECT *
FROM healthcare_claims
LIMIT 10;

-- 2. Count total claims
SELECT COUNT(*) AS total_claims
FROM healthcare_claims;

-- 3. Count unique members
SELECT COUNT(DISTINCT member_id) AS total_members
FROM healthcare_claims;

-- 4. Count unique providers
SELECT COUNT(DISTINCT provider_id) AS total_providers
FROM healthcare_claims;

-- 5. Analyze claims by status
SELECT
    claim_status,
    COUNT(*) AS claim_count
FROM healthcare_claims
GROUP BY claim_status
ORDER BY claim_count DESC;

-- 6. Analyze claims by insurance plan
SELECT
    plan_type,
    COUNT(*) AS claim_count
FROM healthcare_claims
GROUP BY plan_type
ORDER BY claim_count DESC;
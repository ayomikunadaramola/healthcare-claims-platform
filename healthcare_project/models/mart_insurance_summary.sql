SELECT
    insurance_type,
    COUNT(*) AS total_claims,
    SUM(claim_amount) AS total_claim_amount,
    AVG(claim_amount) AS avg_claim_amount
FROM {{ ref('fct_claims') }}
GROUP BY insurance_type
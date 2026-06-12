SELECT
    provider_id,
    provider_name,
    provider_type,
    provider_city,
    COUNT(*) AS total_claims,
    SUM(claim_amount) AS total_claim_amount,
    AVG(claim_amount) AS avg_claim_amount,
    AVG(provider_rating) AS avg_provider_rating
FROM {{ ref('fct_claims') }}
GROUP BY
    provider_id,
    provider_name,
    provider_type,
    provider_city
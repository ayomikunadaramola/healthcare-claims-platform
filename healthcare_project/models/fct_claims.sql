SELECT
    c.claim_id,
    c.patient_id,
    c.provider_id,
    c.diagnosis_code,
    c.procedure_code,
    c.claim_amount,
    c.claim_status,
    c.claim_date,
    c.submitted_at,
    p.patient_name,
    p.gender,
    p.age,
    p.city AS patient_city,
    p.insurance_type,
    pr.provider_name,
    pr.provider_type,
    pr.city AS provider_city,
    pr.rating AS provider_rating
FROM {{ ref('stg_claims') }} c
LEFT JOIN {{ ref('stg_patients') }} p
    ON c.patient_id = p.patient_id
LEFT JOIN {{ ref('stg_providers') }} pr
    ON c.provider_id = pr.provider_id
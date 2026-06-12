SELECT
    claim_id,
    patient_id,
    provider_id,
    diagnosis_code,
    procedure_code,
    claim_amount,
    claim_status,
    claim_date,
    submitted_at
FROM public.bronze_claims
CREATE TABLE IF NOT EXISTS bronze_claims (
    claim_id INT PRIMARY KEY,
    patient_id INT,
    provider_id INT,
    diagnosis_code VARCHAR(20),
    procedure_code VARCHAR(20),
    claim_amount NUMERIC,
    claim_status VARCHAR(50),
    claim_date DATE,
    submitted_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS bronze_patients (
    patient_id INT PRIMARY KEY,
    patient_name VARCHAR(100),
    gender VARCHAR(20),
    age INT,
    city VARCHAR(100),
    insurance_type VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS bronze_providers (
    provider_id INT PRIMARY KEY,
    provider_name VARCHAR(150),
    provider_type VARCHAR(100),
    city VARCHAR(100),
    rating NUMERIC
);
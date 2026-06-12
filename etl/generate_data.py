from faker import Faker
import pandas as pd
import os 
import random
from datetime import datetime, timedelta 

os.makedirs("data/bronze", exist_ok=True)
os.makedirs("data/silver", exist_ok=True)
os.makedirs("data/gold", exist_ok=True)

fake = Faker()

NUM_PATIENTS = 3000
NUM_PROVIDERS = 300
NUM_CLAIMS = 15000

cities = ["Lagos", "Abuja", "Ibadan", "Port Harcourt", "Benin City"]
genders = ["Male", "Female"]
insurance_types = ["HMO", "Private", "Government", "Corporate"]
provider_types = ["Hospital", "Clinic", "Diagnostic Center", "Pharmacy"]
claim_statuses = ["Approved", "Rejected", "Pending"]
diagnosis_codes = ["A10", "B20", "C30", "D40", "E50", "F60"]
procedure_codes = ["P100", "P200", "P300", "P400", "P500"]

patients = []
for i in range(1, NUM_PATIENTS + 1):
    patients.append({
        "patient_id": i,
        "patient_name": fake.name(),
        "gender": random.choice(genders),
        "age": random.randint(1, 90),
        "city": random.choice(cities),
        "insurance_type": random.choice(insurance_types)
    })

providers = []
for i in range(1, NUM_PROVIDERS + 1):
    providers.append({
        "provider_id": i,
        "provider_name": fake.company(),
        "provider_type": random.choice(provider_types),
        "city": random.choice(cities),
        "rating": round(random.uniform(2.5, 5.0), 2)
    })

claims = []
for i in range(1, NUM_CLAIMS + 1):
    claim_date = fake.date_between(start_date="-180d", end_date="today")
    submitted_at = datetime.combine(claim_date, datetime.min.time()) + timedelta(
        hours=random.randint(1, 72)
    )

    claims.append({
        "claim_id": i,
        "patient_id": random.randint(1, NUM_PATIENTS),
        "provider_id": random.randint(1, NUM_PROVIDERS),
        "diagnosis_code": random.choice(diagnosis_codes),
        "procedure_code": random.choice(procedure_codes),
        "claim_amount": round(random.uniform(5000, 500000), 2),
        "claim_status": random.choice(claim_statuses),
        "claim_date": claim_date,
        "submitted_at": submitted_at
    })

pd.DataFrame(patients).to_csv("data/bronze/patients.csv", index=False)
pd.DataFrame(providers).to_csv("data/bronze/providers.csv", index=False)
pd.DataFrame(claims).to_csv("data/bronze/claims.csv", index=False)

print("Synthetic healthcare claims data generated successfully.")
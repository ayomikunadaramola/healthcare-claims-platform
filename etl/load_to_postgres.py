import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://healthcare_user:healthcare_pass@localhost:5435/healthcare_db"
)

patients = pd.read_csv("data/bronze/patients.csv")
providers = pd.read_csv("data/bronze/providers.csv")
claims = pd.read_csv("data/bronze/claims.csv")

patients.to_sql("bronze_patients", engine, if_exists="append", index=False)
providers.to_sql("bronze_providers", engine, if_exists="append", index=False)
claims.to_sql("bronze_claims", engine, if_exists="append", index=False)

print("Healthcare data loaded into PostgreSQL successfully.")
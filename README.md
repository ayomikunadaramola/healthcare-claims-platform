# Healthcare Claims Analytics Platform

## 🏥 Project Overview

The Healthcare Claims Analytics Platform is an end-to-end data engineering project designed to simulate a real-world healthcare insurance claims processing environment.

The platform generates synthetic healthcare claims data, ingests and stores it in PostgreSQL, transforms it using dbt, validates data quality through automated tests, and presents business insights through an interactive Streamlit dashboard.

This project demonstrates modern data engineering practices including data modeling, ETL development, analytics engineering, data quality testing, and dashboard development.

---

## 🎯 Business Problem

Healthcare insurance organizations process thousands of claims daily from hospitals, clinics, and healthcare providers.

Without a centralized analytics platform, stakeholders face challenges such as:

* Tracking claim approval and rejection rates
* Identifying high-cost healthcare providers
* Monitoring healthcare spending across cities
* Detecting unusual claim trends
* Measuring provider performance
* Producing executive-level reports

This platform solves these challenges by transforming raw claims data into actionable business insights.

---

# 🏗️ Architecture

```text
                    ┌─────────────────────┐
                    │ Synthetic Claims    │
                    │ Data Generator      │
                    │ (Python + Faker)    │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ CSV Files           │
                    │ Bronze Layer        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Python ETL          │
                    │ SQLAlchemy          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ PostgreSQL          │
                    │ Bronze Tables       │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ dbt Staging Models  │
                    │ (Silver Layer)      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ dbt Fact Model      │
                    │ fct_claims          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Analytics Marts     │
                    │ (Gold Layer)        │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Streamlit Dashboard │
                    │ Executive Insights  │
                    └─────────────────────┘
```

---

## ⚙️ Tech Stack

| Component            | Technology          |
| -------------------- | ------------------- |
| Programming Language | Python              |
| Data Generation      | Faker               |
| Database             | PostgreSQL 15       |
| Containerization     | Docker              |
| Data Transformation  | dbt                 |
| Data Validation      | dbt Tests           |
| ETL Framework        | Pandas + SQLAlchemy |
| Dashboard            | Streamlit           |
| Version Control      | Git                 |
| Repository Hosting   | GitHub              |

---

# 🗂️ Project Structure

```text
healthcare-claims-platform
│
├── data
│   ├── bronze
│   ├── silver
│   └── gold
│
├── etl
│   ├── generate_data.py
│   └── load_to_postgres.py
│
├── healthcare_project
│   ├── models
│   ├── tests
│   ├── macros
│   └── dbt_project.yml
│
├── dashboard
│   └── app.py
│
├── screenshots
│
├── sql
│   └── init.sql
│
├── docker-compose.yml
│
├── requirements.txt
│
└── README.md
```

---

# 🗄️ Data Model

## Bronze Layer

Raw operational data loaded into PostgreSQL.

### bronze_patients

| Column             |
| ------------------ |
| patient_id         |
| patient_name       |
| gender             |
| age                |
| insurance_provider |
| city               |

### bronze_providers

| Column        |
| ------------- |
| provider_id   |
| provider_name |
| provider_type |
| city          |

### bronze_claims

| Column         |
| -------------- |
| claim_id       |
| patient_id     |
| provider_id    |
| diagnosis_code |
| procedure_code |
| claim_amount   |
| claim_status   |
| claim_date     |
| submitted_at   |

---

# 🔄 Pipeline Workflow

### Step 1: Generate Synthetic Data

```bash
python etl/generate_data.py
```

Generates:

```text
patients.csv
providers.csv
claims.csv
```

---

### Step 2: Load Data into PostgreSQL

```bash
python etl/load_to_postgres.py
```

Creates:

```text
bronze_patients
bronze_providers
bronze_claims
```

---

### Step 3: Transform Data with dbt

```bash
dbt run
```

Creates:

```text
stg_patients
stg_providers
stg_claims

fct_claims

mart_claim_status
mart_cost_by_city
mart_provider_performance
mart_insurance_summary
```

---

### Step 4: Run Data Quality Tests

```bash
dbt test
```

Validates:

* Not Null Constraints
* Unique Primary Keys
* Referential Integrity
* Data Consistency

---

### Step 5: Launch Dashboard

```bash
streamlit run dashboard/app.py
```

---

# 📊 dbt Models

## Staging Models (Silver Layer)

### stg_patients

Standardized patient records.

### stg_providers

Standardized provider records.

### stg_claims

Cleaned claims dataset.

---

## Fact Model

### fct_claims

Central claims fact table used by downstream analytics.

Contains:

* Claim Amount
* Provider Information
* Patient Information
* Claim Status
* Insurance Provider

---

## Gold Layer Analytics Marts

### mart_claim_status

Tracks:

* Approved Claims
* Rejected Claims
* Pending Claims

---

### mart_cost_by_city

Tracks:

* Total Claims
* Healthcare Cost by City
* Average Claim Amount

---

### mart_provider_performance

Tracks:

* Provider Ranking
* Claim Volume
* Total Claim Value

---

### mart_insurance_summary

Tracks:

* Insurance Provider Performance
* Claim Totals
* Cost Analysis

---

# ✅ Data Quality Tests

Implemented using dbt.

### Tests Executed

| Test                  |
| --------------------- |
| unique_claim_id       |
| not_null_claim_id     |
| unique_patient_id     |
| not_null_patient_id   |
| unique_provider_id    |
| not_null_provider_id  |
| not_null_claim_amount |
| not_null_claim_status |

### Test Results

```text
PASS = 16
WARN = 0
ERROR = 0
```

---

# 📸 Dashboard Screenshots

## Healthcare Claims Analytics Dashboard

```markdown
screenshots/Healthcare Claims Dashboard.png
```

### Dashboard KPIs

* Total Claims
* Total Claim Amount
* Average Claim Value
* Approval Rate

### Visualizations

* Claims by Status
* Claim Cost by City
* Top Providers
* Insurance Summary

---

## dbt Run Success

```markdown
screenshots/dbt run success.png
```

---

## dbt Test Success

```markdown
screenshots/dbt test success.png
```

---

## PostgreSQL Views

```markdown
screenshots/PostgreSQL Views Created.png
```

---

# 🚀 How to Run Locally

## 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/healthcare-claims-platform.git

cd healthcare-claims-platform
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv

venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Start PostgreSQL & pgAdmin

```bash
docker compose up -d
```

---

## 5. Generate Synthetic Data

```bash
python etl/generate_data.py
```

---

## 6. Load Data into PostgreSQL

```bash
python etl/load_to_postgres.py
```

---

## 7. Run dbt Models

```bash
cd healthcare_project

dbt run
```

---

## 8. Execute Data Quality Tests

```bash
dbt test
```

---

## 9. Launch Dashboard

```bash
cd ..

streamlit run dashboard/app.py
```

---

# 📈 Key Outcomes

* Generated 15,000 synthetic healthcare claims
* Built an end-to-end ETL pipeline
* Implemented Bronze → Silver → Gold architecture
* Created reusable dbt transformation models
* Automated data quality testing
* Delivered an executive healthcare analytics dashboard
* Demonstrated modern Data Engineering and Analytics Engineering practices

---

## 👨‍💻 Author

**Ayomikun Adaramola**
Senior Data Engineer

* Portfolio: [https://ayomikun-adaramola.netlify.app](https://ayomikun-adaramola.netlify.app)
* LinkedIn: [https://www.linkedin.com/in/ayomikun-adaramola-/](https://www.linkedin.com/in/ayomikun-adaramola-/)
* GitHub: [https://github.com/ayomikunadaramola](https://github.com/ayomikunadaramola)

---

### ⭐ If you found this project useful, please star the repository.

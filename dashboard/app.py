import pandas as pd
import streamlit as st
from sqlalchemy import create_engine

st.set_page_config(page_title="Healthcare Claims Dashboard", layout="wide")

engine = create_engine(
    "postgresql://healthcare_user:healthcare_pass@localhost:5435/healthcare_db"
)

st.title("🏥 Healthcare Claims Analytics Dashboard")

claim_status_df = pd.read_sql("SELECT * FROM mart_claim_status", engine)
provider_df = pd.read_sql(
    "SELECT * FROM mart_provider_performance ORDER BY total_claim_amount DESC LIMIT 10",
    engine
)
city_df = pd.read_sql("SELECT * FROM mart_cost_by_city", engine)
insurance_df = pd.read_sql("SELECT * FROM mart_insurance_summary", engine)

total_claims = claim_status_df["total_claims"].sum()
total_amount = claim_status_df["total_claim_amount"].sum()
avg_claim = claim_status_df["avg_claim_amount"].mean()
approved_claims = claim_status_df[
    claim_status_df["claim_status"] == "Approved"
]["total_claims"].sum()

approval_rate = (approved_claims / total_claims) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Claims", f"{total_claims:,}")
col2.metric("Total Claim Amount", f"₦{total_amount:,.2f}")
col3.metric("Average Claim", f"₦{avg_claim:,.2f}")
col4.metric("Approval Rate", f"{approval_rate:.2f}%")

st.subheader("Claims by Status")
st.dataframe(claim_status_df, use_container_width=True)
st.bar_chart(claim_status_df.set_index("claim_status")["total_claims"])

st.subheader("Claim Cost by City")
st.dataframe(city_df, use_container_width=True)
st.bar_chart(city_df.set_index("provider_city")["total_claim_amount"])

st.subheader("Insurance Type Summary")
st.dataframe(insurance_df, use_container_width=True)
st.bar_chart(insurance_df.set_index("insurance_type")["total_claim_amount"])

st.subheader("Top Providers by Claim Amount")
st.dataframe(provider_df, use_container_width=True)
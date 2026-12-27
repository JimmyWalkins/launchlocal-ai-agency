"""
LaunchLocal AI Agency Dashboard
Streamlit UI for managing the agency
"""
import streamlit as st
import pandas as pd
from database import init_db, get_leads
from agents.lead_generator import generate_sample_leads
from agents.outreach_agent import cold_email_sequence, cold_sms_sequence
from agents.ai_preview_agent import generate_full_preview
from orchestrator import run_full_pipeline

st.set_page_config(page_title="Launch Local AI Agency", layout="wide")

st.title("🚀 Launch Local AI Marketing Agency")
st.caption("Lead Gen → Cold Outreach → AI Previews → Autopilot Delivery")

st.sidebar.header("Actions")
if st.sidebar.button("Initialize Database"):
    init_db()
    st.sidebar.success("DB ready")

if st.sidebar.button("Generate Sample Leads"):
    generate_sample_leads(10)
    st.sidebar.success("10 leads created")

if st.sidebar.button("Run Full Pipeline Demo"):
    with st.spinner("Running pipeline..."):
        run_full_pipeline()
    st.sidebar.success("Pipeline complete! Check logs.")

tab1, tab2, tab3, tab4 = st.tabs(["Leads", "Outreach", "Previews", "Customers"])

with tab1:
    st.header("Leads")
    leads = get_leads()
    if leads:
        df = pd.DataFrame(leads)
        st.dataframe(df[["id", "business_name", "industry", "location", "status", "email", "phone"]])
    else:
        st.info("No leads yet. Generate some!")

with tab2:
    st.header("Cold Outreach")
    new_leads = get_leads(status="new")
    if new_leads:
        selected = st.selectbox("Select lead for outreach", [f"{l['id']}: {l['business_name']}" for l in new_leads])
        if st.button("Send Email + SMS Sequence"):
            lead_id = int(selected.split(":")[0])
            lead = next(l for l in new_leads if l["id"] == lead_id)
            cold_email_sequence(lead)
            cold_sms_sequence(lead)
            st.success("Outreach sequences started!")

with tab3:
    st.header("AI Asset Previews")
    contacted = get_leads(status="contacted")
    if contacted:
        sel = st.selectbox("Generate preview for", [f"{l['id']}: {l['business_name']}" for l in contacted])
        if st.button("Generate Website + Ads + SEO Preview"):
            lead_id = int(sel.split(":")[0])
            lead = next(l for l in contacted if l["id"] == lead_id)
            preview = generate_full_preview(lead)
            st.success("Preview generated!")
            st.code(preview["seo"], language="text")
            st.json(preview["ads"])

with tab4:
    st.header("Paid Customers & Autopilot")
    st.info("Once a lead converts, the system automatically builds website, sets up ads, and runs local SEO.")
    st.write("Use the 'Run Full Pipeline Demo' button to see end-to-end flow.")

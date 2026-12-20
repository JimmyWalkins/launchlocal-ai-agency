"""
Orchestrator - Runs the full agency pipeline on autopilot
"""
from database import init_db, get_leads, convert_to_customer
from agents.lead_generator import generate_sample_leads
from agents.outreach_agent import cold_email_sequence, cold_sms_sequence
from agents.ai_preview_agent import generate_full_preview
from agents.website_agent import build_production_website
from agents.ads_agent import setup_google_ads_campaign, setup_facebook_ads_campaign
from agents.seo_agent import run_monthly_seo_autopilot
import sqlite3
import os

def run_full_pipeline():
    init_db()
    
    # 1. Generate / import leads
    print("=== Generating Leads ===")
    generate_sample_leads(5)
    leads = get_leads(status='new')
    
    # 2. Cold outreach
    print("\n=== Starting Cold Outreach ===")
    for lead in leads[:3]:  # Limit for demo
        cold_email_sequence(lead)
        cold_sms_sequence(lead)
    
    # 3. Generate previews for interested leads (simulate)
    print("\n=== Generating Asset Previews ===")
    contacted = get_leads(status='contacted')
    for lead in contacted[:2]:
        generate_full_preview(lead)
    
    # 4. Simulate conversion and full delivery
    print("\n=== Converting Lead to Customer & Delivering Services ===")
    if contacted:
        lead = contacted[0]
        cust_id = convert_to_customer(lead['id'], package="local_growth_pro", monthly_fee=799.0)
        if cust_id:
            # Get customer
            conn = sqlite3.connect(os.getenv("DATABASE_PATH", "./data/agency.db"))
            conn.row_factory = sqlite3.Row
            c = conn.cursor()
            c.execute("SELECT * FROM customers WHERE id = ?", (cust_id,))
            customer = dict(c.fetchone())
            conn.close()
            
            # Build & deploy website
            url = build_production_website(customer)
            print(f"Website deployed: {url}")
            
            # Setup ads
            setup_google_ads_campaign(customer)
            setup_facebook_ads_campaign(customer)
            
            # Run SEO
            run_monthly_seo_autopilot(customer)
            
            print(f"\n✅ Full service delivery completed for customer {cust_id}")

if __name__ == "__main__":
    run_full_pipeline()

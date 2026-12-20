"""
Lead Generator Agent
Simulates or integrates with scrapers, forms, ads, etc.
"""
import random
from database import add_lead, get_leads
from datetime import datetime

SAMPLE_INDUSTRIES = ["Plumber", "HVAC", "Dentist", "Lawyer", "Restaurant", "Real Estate", "Auto Repair", "Landscaping", "Electrician", "Roofing"]
SAMPLE_LOCATIONS = ["Bakersfield, CA", "Fresno, CA", "Los Angeles, CA", "Sacramento, CA", "San Diego, CA"]

def generate_sample_leads(count: int = 10):
    """Generate sample leads for demo. Replace with real scraper/API."""
    leads_created = []
    for i in range(count):
        industry = random.choice(SAMPLE_INDUSTRIES)
        data = {
            "name": f"Owner {i+1}",
            "business_name": f"{industry} Pros {random.randint(1,99)}",
            "email": f"contact{i+1}@{industry.lower().replace(' ', '')}.com",
            "phone": f"+1661{random.randint(1000000,9999999)}",
            "industry": industry,
            "location": random.choice(SAMPLE_LOCATIONS),
            "source": random.choice(["Google Ads", "Facebook", "Referral", "Cold List", "Website Form"]),
            "notes": f"Interested in local SEO and website redesign. Budget ~$500-1500/mo."
        }
        lead_id = add_lead(data)
        leads_created.append(lead_id)
    return leads_created

def import_from_csv(filepath: str):
    """Import leads from CSV. Expected columns: name,business_name,email,phone,industry,location"""
    import pandas as pd
    df = pd.read_csv(filepath)
    ids = []
    for _, row in df.iterrows():
        data = row.to_dict()
        ids.append(add_lead(data))
    return ids

# TODO: Integrate with Apollo, Clay, LinkedIn scraper, Google Maps scraper, etc.
def scrape_google_maps(query: str, location: str, max_results: int = 20):
    """Placeholder for Google Maps lead scraper."""
    print(f"Would scrape: {query} in {location}")
    return []

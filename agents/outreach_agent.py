"""
Outreach Agent - Auto cold contact and AI responder for Email + SMS
"""
import os
from database import update_lead_status, log_outreach, get_leads
from datetime import datetime

# Placeholders - replace with real API calls
def send_email(to: str, subject: str, body: str) -> bool:
    print(f"[EMAIL] To: {to}\nSubject: {subject}\n{body}\n---")
    # Real: use SendGrid or SMTP
    return True

def send_sms(to: str, body: str) -> bool:
    print(f"[SMS] To: {to}\n{body}\n---")
    # Real: Twilio
    return True

def cold_email_sequence(lead: dict):
    """Send multi-step cold email sequence"""
    name = lead.get("name", "there")
    business = lead.get("business_name", "your business")
    industry = lead.get("industry", "local service")
    location = lead.get("location", "your area")
    
    emails = [
        {
            "subject": f"Quick idea to get more {industry} customers in {location}",
            "body": f"""Hi {name},

I noticed {business} serves {location}. Most {industry} businesses miss 30-40% of potential leads because of slow follow-up and weak online presence.

We built an AI system that:
• Responds to every lead in under 60 seconds via SMS + email
• Generates custom website & ad previews in minutes
• Handles local SEO and ads on autopilot

Would you like to see a free preview of what your Google ranking + website could look like?

Best,
Launch Local 661 Team
Bakersfield, CA
"""
        },
    ]
    
    for email in emails:
        send_email(lead["email"], email["subject"], email["body"])
        log_outreach(lead["id"], "email", email["body"])
    
    update_lead_status(lead["id"], "contacted")
    print(f"Cold email sequence started for {business}")

def cold_sms_sequence(lead: dict):
    """Send cold SMS sequence"""
    name = lead.get("name", "there")
    business = lead.get("business_name", "your business")
    
    sms = f"Hi {name}, this is Launch Local. We help {business} get more customers with AI-powered websites, ads & local SEO. Want a free preview of your new site? Reply YES."
    
    send_sms(lead["phone"], sms)
    log_outreach(lead["id"], "sms", sms)
    print(f"Cold SMS sent to {business}")

def ai_responder(incoming_message: str, lead: dict) -> str:
    """AI-powered responder for inbound SMS/email"""
    msg_lower = incoming_message.lower()
    
    if any(word in msg_lower for word in ["yes", "interested", "preview", "sure", "ok"]):
        return f"Great! I'm generating a custom website mockup and local SEO report for {lead.get('business_name')} right now. You'll receive it in under 2 minutes. What's the best email to send the full package to?"
    elif any(word in msg_lower for word in ["no", "not interested", "stop"]):
        return "No problem at all. I'll remove you from our outreach. Have a great day!"
    else:
        return f"Thanks for the reply! To help {lead.get('business_name')} get more local customers, can I send over a free website + ads preview?"

def handle_inbound_sms(from_number: str, body: str):
    leads = get_leads()
    lead = next((l for l in leads if l.get("phone") == from_number), None)
    if lead:
        response = ai_responder(body, lead)
        send_sms(from_number, response)
        log_outreach(lead["id"], "sms_inbound", body)
        return response
    return "Thanks for your message."

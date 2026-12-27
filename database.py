"""
Database models for LaunchLocal AI Agency
SQLite-based for simplicity. Switch to Postgres for production.
"""
import sqlite3
import os
from datetime import datetime
from typing import Optional, List, Dict

DB_PATH = os.getenv("DATABASE_PATH", "./data/agency.db")

def get_connection():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    c = conn.cursor()
    
    # Leads table
    c.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            business_name TEXT,
            email TEXT,
            phone TEXT,
            industry TEXT,
            location TEXT,
            source TEXT,
            status TEXT DEFAULT 'new',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Customers table
    c.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER,
            package TEXT,
            monthly_fee REAL,
            status TEXT DEFAULT 'active',
            website_url TEXT,
            google_ads_id TEXT,
            facebook_ads_id TEXT,
            gbp_optimized BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lead_id) REFERENCES leads(id)
        )
    """)
    
    # Outreach logs
    c.execute("""
        CREATE TABLE IF NOT EXISTS outreach_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER,
            channel TEXT,  -- email or sms
            message TEXT,
            status TEXT,
            sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lead_id) REFERENCES leads(id)
        )
    """)
    
    # Previews
    c.execute("""
        CREATE TABLE IF NOT EXISTS previews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER,
            type TEXT,  -- website, ad, seo
            content TEXT,
            image_url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (lead_id) REFERENCES leads(id)
        )
    """)
    
    conn.commit()
    conn.close()
    print("Database initialized.")

def add_lead(data: Dict) -> int:
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO leads (name, business_name, email, phone, industry, location, source, notes)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("name"), data.get("business_name"), data.get("email"),
        data.get("phone"), data.get("industry"), data.get("location"),
        data.get("source"), data.get("notes")
    ))
    lead_id = c.lastrowid
    conn.commit()
    conn.close()
    return lead_id

def get_leads(status: Optional[str] = None) -> List[Dict]:
    conn = get_connection()
    c = conn.cursor()
    if status:
        c.execute("SELECT * FROM leads WHERE status = ? ORDER BY created_at DESC", (status,))
    else:
        c.execute("SELECT * FROM leads ORDER BY created_at DESC")
    rows = [dict(row) for row in c.fetchall()]
    conn.close()
    return rows

def update_lead_status(lead_id: int, status: str):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE leads SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (status, lead_id))
    conn.commit()
    conn.close()

def convert_to_customer(lead_id: int, package: str, monthly_fee: float) -> Optional[int]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO customers (lead_id, package, monthly_fee)
        VALUES (?, ?, ?)
    """, (lead_id, package, monthly_fee))
    cust_id = c.lastrowid
    update_lead_status(lead_id, "converted")
    conn.commit()
    conn.close()
    return cust_id

def log_outreach(lead_id: int, channel: str, message: str, status: str = "sent"):
    conn = get_connection()
    c = conn.cursor()
    c.execute("""
        INSERT INTO outreach_logs (lead_id, channel, message, status)
        VALUES (?, ?, ?, ?)
    """, (lead_id, channel, message, status))
    conn.commit()
    conn.close()

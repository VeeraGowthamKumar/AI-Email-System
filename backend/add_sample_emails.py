#!/usr/bin/env python3
"""
Add sample emails to test the AI Communication Assistant
Run this after starting the backend server
"""

import requests
import json
from datetime import datetime, timezone

BASE_URL = "http://127.0.0.1:8000"

# Sample emails with different characteristics
SAMPLE_EMAILS = [
    {
        "message_id": "support-001",
        "sender": "john.doe@company.com",
        "subject": "Support: Cannot access Pro features",
        "body": "Hi team, I'm having trouble accessing the advanced features in my Pro subscription. I've tried logging out and back in but still can't see the premium options. Please help!",
        "received_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "message_id": "urgent-002",
        "sender": "sarah.smith@enterprise.com",
        "subject": "URGENT: System down, cannot process orders",
        "body": "CRITICAL ISSUE: Our entire order processing system is down. Customers cannot place orders and we're losing business. This needs immediate attention. Phone: +1-555-123-4567",
        "received_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "message_id": "feedback-003",
        "sender": "happy.customer@example.com",
        "subject": "Thank you for great support!",
        "body": "I just wanted to say thank you for the excellent customer service. Your team resolved my issue quickly and professionally. I'm very satisfied with the Pro plan features.",
        "received_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "message_id": "billing-004",
        "sender": "finance@startup.com",
        "subject": "Billing question about Enterprise plan",
        "body": "Hi, we're considering upgrading to the Enterprise plan but have some questions about the pricing structure. Can someone from your team reach out? My email is finance@startup.com",
        "received_at": datetime.now(timezone.utc).isoformat(),
    },
    {
        "message_id": "technical-005",
        "sender": "dev.team@techcorp.com",
        "subject": "API integration issue with Basic plan",
        "body": "We're experiencing problems with the API integration. Getting 403 errors when trying to access endpoints. We're on the Basic plan - do we need to upgrade for API access?",
        "received_at": datetime.now(timezone.utc).isoformat(),
    }
]

def add_email(email_data):
    """Add a single email"""
    try:
        resp = requests.post(f"{BASE_URL}/api/emails/", json=email_data)
        if resp.status_code == 200:
            print(f"✅ Added email: {email_data['subject']}")
            return resp.json()["id"]
        else:
            print(f"❌ Failed to add email: {resp.status_code} - {resp.text}")
            return None
    except Exception as e:
        print(f"❌ Error adding email: {e}")
        return None

def main():
    """Add all sample emails"""
    print("=== Adding Sample Emails ===\n")
    
    added_ids = []
    for email in SAMPLE_EMAILS:
        email_id = add_email(email)
        if email_id:
            added_ids.append(email_id)
    
    print(f"\n📧 Added {len(added_ids)} emails successfully!")
    
    if added_ids:
        print("\nNow you can:")
        print("1. View emails at: http://localhost:5173 (Emails tab)")
        print("2. Process emails: POST /api/process/run")
        print("3. View drafts: GET /api/responses/drafts")
        
        # Show the emails that were added
        print("\n📋 Added emails:")
        for email in SAMPLE_EMAILS:
            print(f"  • {email['subject']} (from {email['sender']})")

if __name__ == "__main__":
    main()

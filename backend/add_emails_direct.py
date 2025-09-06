#!/usr/bin/env python3
"""
Add emails directly to database without API
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db import SessionLocal
from app.init_db import init_db
from app.models import Email, DraftResponse
from app.services.pipeline import classify_and_extract, make_draft
from datetime import datetime

# Custom emails provided by user
CUSTOM_EMAILS = [
    {
        "message_id": "custom-001",
        "sender": "eve@startup.io",
        "subject": "Help required with account verification",
        "body": "Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",
        "received_at": "2025-08-19T00:58:09Z",
    },
    {
        "message_id": "custom-002",
        "sender": "diana@client.co",
        "subject": "General query about subscription",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "received_at": "2025-08-25T00:58:09Z",
    },
    {
        "message_id": "custom-003",
        "sender": "eve@startup.io",
        "subject": "Immediate support needed for billing error",
        "body": "Hello, I wanted to understand the pricing tiers better. Could you share a detailed breakdown?",
        "received_at": "2025-08-20T12:58:09Z",
    },
    {
        "message_id": "custom-004",
        "sender": "alice@example.com",
        "subject": "Urgent request: system access blocked",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "received_at": "2025-08-21T21:58:09Z",
    },
    {
        "message_id": "custom-005",
        "sender": "eve@startup.io",
        "subject": "Question: integration with API",
        "body": "Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",
        "received_at": "2025-08-20T04:58:09Z",
    },
    {
        "message_id": "custom-006",
        "sender": "alice@example.com",
        "subject": "Critical help needed for downtime",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "received_at": "2025-08-18T08:58:09Z",
    },
    {
        "message_id": "custom-007",
        "sender": "diana@client.co",
        "subject": "Help required with account verification",
        "body": "There is a billing error where I was charged twice. This needs immediate correction.",
        "received_at": "2025-08-20T19:58:09Z",
    },
    {
        "message_id": "custom-008",
        "sender": "diana@client.co",
        "subject": "Support needed for login issue",
        "body": "I am facing issues with verifying my account. The verification email never arrived. Can you assist?",
        "received_at": "2025-08-23T06:58:09Z",
    },
    {
        "message_id": "custom-009",
        "sender": "alice@example.com",
        "subject": "General query about subscription",
        "body": "Our servers are down, and we need immediate support. This is highly critical.",
        "received_at": "2025-08-26T02:58:09Z",
    },
    {
        "message_id": "custom-010",
        "sender": "alice@example.com",
        "subject": "Help required with account verification",
        "body": "Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",
        "received_at": "2025-08-21T13:58:09Z",
    },
    {
        "message_id": "custom-011",
        "sender": "diana@client.co",
        "subject": "Support needed for login issue",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "received_at": "2025-08-26T15:58:09Z",
    },
    {
        "message_id": "custom-012",
        "sender": "alice@example.com",
        "subject": "Help required with account verification",
        "body": "Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",
        "received_at": "2025-08-24T05:58:09Z",
    },
    {
        "message_id": "custom-013",
        "sender": "eve@startup.io",
        "subject": "Critical help needed for downtime",
        "body": "Our servers are down, and we need immediate support. This is highly critical.",
        "received_at": "2025-08-21T19:58:09Z",
    },
    {
        "message_id": "custom-014",
        "sender": "alice@example.com",
        "subject": "Query about product pricing",
        "body": "There is a billing error where I was charged twice. This needs immediate correction.",
        "received_at": "2025-08-24T13:58:09Z",
    },
    {
        "message_id": "custom-015",
        "sender": "alice@example.com",
        "subject": "General query about subscription",
        "body": "I am facing issues with verifying my account. The verification email never arrived. Can you assist?",
        "received_at": "2025-08-26T01:58:09Z",
    },
    {
        "message_id": "custom-016",
        "sender": "alice@example.com",
        "subject": "Immediate support needed for billing error",
        "body": "Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",
        "received_at": "2025-08-19T07:58:09Z",
    },
    {
        "message_id": "custom-017",
        "sender": "charlie@partner.org",
        "subject": "Help required with account verification",
        "body": "This is urgent – our system is completely inaccessible, and this is affecting our operations.",
        "received_at": "2025-08-18T00:58:09Z",
    },
    {
        "message_id": "custom-018",
        "sender": "diana@client.co",
        "subject": "Request for refund process clarification",
        "body": "Could you clarify the steps involved in requesting a refund? I submitted one last week but have no update.",
        "received_at": "2025-08-22T17:58:09Z",
    },
    {
        "message_id": "custom-019",
        "sender": "eve@startup.io",
        "subject": "Query about product pricing",
        "body": "Our servers are down, and we need immediate support. This is highly critical.",
        "received_at": "2025-08-22T09:58:09Z",
    },
    {
        "message_id": "custom-020",
        "sender": "bob@customer.com",
        "subject": "Urgent request: system access blocked",
        "body": "Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",
        "received_at": "2025-08-19T13:58:09Z",
    }
]

def add_emails_direct():
    """Add emails directly to database"""
    print("=== Adding Emails Directly to Database ===\n")
    
    # Initialize database
    init_db()
    
    db = SessionLocal()
    added_count = 0
    
    try:
        for email_data in CUSTOM_EMAILS:
            # Check if email already exists
            existing = db.query(Email).filter(Email.message_id == email_data["message_id"]).first()
            if existing:
                print(f"⚠️  Email already exists: {email_data['subject']}")
                continue
            
            # Parse datetime
            received_at = datetime.fromisoformat(email_data["received_at"].replace('Z', '+00:00'))
            
            # Classify and extract information
            extracted = classify_and_extract(email_data["subject"], email_data["body"])
            
            # Create email record
            email = Email(
                message_id=email_data["message_id"],
                sender=email_data["sender"],
                subject=email_data["subject"],
                body=email_data["body"],
                received_at=received_at,
                sentiment=extracted.get("sentiment"),
                priority=extracted.get("priority"),
                phone=extracted.get("phone"),
                alt_email=extracted.get("alt_email"),
                product=extracted.get("product"),
            )
            
            db.add(email)
            db.commit()
            db.refresh(email)
            
            # Create draft response
            draft_text = make_draft(email.subject, email.body, extracted)
            draft = DraftResponse(
                email_id=email.id,
                draft_text=draft_text
            )
            
            db.add(draft)
            db.commit()
            
            print(f"✅ Added: {email.subject} (Priority: {email.priority}, Sentiment: {email.sentiment})")
            added_count += 1
            
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()
    
    print(f"\n📧 Successfully added {added_count} emails with AI analysis!")
    print(f"📊 Total emails in database: {db.query(Email).count()}")
    
    return added_count

if __name__ == "__main__":
    add_emails_direct()

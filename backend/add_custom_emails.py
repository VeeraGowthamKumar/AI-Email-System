#!/usr/bin/env python3
"""
Add custom emails to test the AI Communication Assistant
"""

import requests
import json
from datetime import datetime, timezone

BASE_URL = "http://127.0.0.1:8000"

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

def process_emails():
    """Process all emails to generate sentiment, priority, and drafts"""
    try:
        resp = requests.post(f"{BASE_URL}/api/process/run")
        if resp.status_code == 200:
            print(f"✅ Processed emails: {resp.json()['processed']} emails")
            return True
        else:
            print(f"❌ Failed to process emails: {resp.status_code} - {resp.text}")
            return False
    except Exception as e:
        print(f"❌ Error processing emails: {e}")
        return False

def main():
    """Add all custom emails and process them"""
    print("=== Adding Custom Emails ===\n")
    
    added_ids = []
    for email in CUSTOM_EMAILS:
        email_id = add_email(email)
        if email_id:
            added_ids.append(email_id)
    
    print(f"\n📧 Added {len(added_ids)} emails successfully!")
    
    if added_ids:
        print("\n🔄 Processing emails for sentiment analysis and draft generation...")
        if process_emails():
            print("\n✅ All emails processed successfully!")
            print("\nNow you can:")
            print("1. View emails at: http://localhost:5173 (Emails tab)")
            print("2. View drafts at: http://localhost:5173 (Drafts tab)")
            print("3. View analytics at: http://localhost:5173 (Analytics tab)")
            
            # Show summary
            print(f"\n📋 Added {len(CUSTOM_EMAILS)} emails:")
            for email in CUSTOM_EMAILS:
                print(f"  • {email['subject']} (from {email['sender']})")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Import Emails Script
Adds all the provided emails to the AI Communication Assistant
"""

import requests
import json
from datetime import datetime

# Email data from user
EMAILS_DATA = [
    {
        "sender": "eve@startup.io",
        "subject": "Help required with account verification",
        "body": "Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",
        "sent_date": "2025-08-19 00:58:09"
    },
    {
        "sender": "diana@client.co",
        "subject": "General query about subscription",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "sent_date": "2025-08-25 00:58:09"
    },
    {
        "sender": "eve@startup.io",
        "subject": "Immediate support needed for billing error",
        "body": "Hello, I wanted to understand the pricing tiers better. Could you share a detailed breakdown?",
        "sent_date": "2025-08-20 12:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "Urgent request: system access blocked",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "sent_date": "2025-08-21 21:58:09"
    },
    {
        "sender": "eve@startup.io",
        "subject": "Question: integration with API",
        "body": "Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",
        "sent_date": "2025-08-20 04:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "Critical help needed for downtime",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "sent_date": "2025-08-18 08:58:09"
    },
    {
        "sender": "diana@client.co",
        "subject": "Help required with account verification",
        "body": "There is a billing error where I was charged twice. This needs immediate correction.",
        "sent_date": "2025-08-20 19:58:09"
    },
    {
        "sender": "diana@client.co",
        "subject": "Support needed for login issue",
        "body": "I am facing issues with verifying my account. The verification email never arrived. Can you assist?",
        "sent_date": "2025-08-23 06:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "General query about subscription",
        "body": "Our servers are down, and we need immediate support. This is highly critical.",
        "sent_date": "2025-08-26 02:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "Help required with account verification",
        "body": "Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",
        "sent_date": "2025-08-21 13:58:09"
    },
    {
        "sender": "diana@client.co",
        "subject": "Support needed for login issue",
        "body": "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "sent_date": "2025-08-26 15:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "Help required with account verification",
        "body": "Do you support integration with third-party APIs? Specifically, I'm looking for CRM integration options.",
        "sent_date": "2025-08-24 05:58:09"
    },
    {
        "sender": "eve@startup.io",
        "subject": "Critical help needed for downtime",
        "body": "Our servers are down, and we need immediate support. This is highly critical.",
        "sent_date": "2025-08-21 19:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "Query about product pricing",
        "body": "There is a billing error where I was charged twice. This needs immediate correction.",
        "sent_date": "2025-08-24 13:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "General query about subscription",
        "body": "I am facing issues with verifying my account. The verification email never arrived. Can you assist?",
        "sent_date": "2025-08-26 01:58:09"
    },
    {
        "sender": "alice@example.com",
        "subject": "Immediate support needed for billing error",
        "body": "Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",
        "sent_date": "2025-08-19 07:58:09"
    },
    {
        "sender": "charlie@partner.org",
        "subject": "Help required with account verification",
        "body": "This is urgent – our system is completely inaccessible, and this is affecting our operations.",
        "sent_date": "2025-08-18 00:58:09"
    },
    {
        "sender": "diana@client.co",
        "subject": "Request for refund process clarification",
        "body": "Could you clarify the steps involved in requesting a refund? I submitted one last week but have no update.",
        "sent_date": "2025-08-22 17:58:09"
    },
    {
        "sender": "eve@startup.io",
        "subject": "Query about product pricing",
        "body": "Our servers are down, and we need immediate support. This is highly critical.",
        "sent_date": "2025-08-22 09:58:09"
    },
    {
        "sender": "bob@customer.com",
        "subject": "Urgent request: system access blocked",
        "body": "Despite multiple attempts, I cannot reset my password. The reset link doesn't seem to work.",
        "sent_date": "2025-08-19 13:58:09"
    }
]

def add_email(email_data):
    """Add a single email to the system"""
    try:
        response = requests.post(
            "http://localhost:8000/api/emails/",
            json={
                "sender": email_data["sender"],
                "subject": email_data["subject"],
                "body": email_data["body"],
                "received_at": email_data["sent_date"]
            }
        )
        
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, f"Error {response.status_code}: {response.text}"
            
    except requests.exceptions.ConnectionError:
        return False, "Connection error - make sure backend is running on port 8000"
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"

def main():
    print("🚀 Importing Emails to AI Communication Assistant")
    print("=" * 50)
    
    # Check if backend is running
    try:
        health_check = requests.get("http://localhost:8000/health")
        if health_check.status_code != 200:
            print("❌ Backend is not responding properly")
            return
        print("✅ Backend is running")
    except:
        print("❌ Backend is not running. Please start it first:")
        print("   cd backend")
        print("   .\\venv\\Scripts\\python.exe -m uvicorn app.main:app --reload --port 8000")
        return
    
    print(f"\n📧 Adding {len(EMAILS_DATA)} emails...")
    print("-" * 30)
    
    success_count = 0
    failed_count = 0
    
    for i, email in enumerate(EMAILS_DATA, 1):
        print(f"Adding email {i}/{len(EMAILS_DATA)}: {email['subject'][:40]}...")
        
        success, result = add_email(email)
        
        if success:
            print(f"  ✅ Added: {email['subject']}")
            success_count += 1
        else:
            print(f"  ❌ Failed: {result}")
            failed_count += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Import Results:")
    print(f"  ✅ Successfully added: {success_count}")
    print(f"  ❌ Failed: {failed_count}")
    print(f"  📧 Total processed: {len(EMAILS_DATA)}")
    
    if success_count > 0:
        print(f"\n🎯 Next steps:")
        print(f"  1. View emails at: http://localhost:5173 (Emails tab)")
        print(f"  2. Run AI processing: POST /api/process/run")
        print(f"  3. Check analytics at: http://localhost:5173 (Analytics tab)")
    
    if failed_count > 0:
        print(f"\n⚠️  Some emails failed to import. Check the errors above.")

if __name__ == "__main__":
    main()

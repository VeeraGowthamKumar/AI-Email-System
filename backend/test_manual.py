#!/usr/bin/env python3
"""
Manual test script for the AI Communication Assistant API
Run this after starting the backend server
"""

import requests
import json
from datetime import datetime, timezone

BASE_URL = "http://127.0.0.1:8000"

def test_health():
    """Test the health endpoint"""
    print("Testing /health...")
    resp = requests.get(f"{BASE_URL}/health")
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()

def test_create_email():
    """Test creating an email"""
    print("Testing POST /api/emails/...")
    payload = {
        "message_id": "test-1",
        "sender": "user@example.com",
        "subject": "Support: cannot access account",
        "body": "Hi team, I cannot access my Pro plan. Please help ASAP. Alt email: alt@example.com, phone +1 555 123 4567",
        "received_at": datetime.now(timezone.utc).isoformat(),
    }
    resp = requests.post(f"{BASE_URL}/api/emails/", json=payload)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()
    return resp.json()["id"]

def test_list_emails():
    """Test listing emails"""
    print("Testing GET /api/emails/...")
    resp = requests.get(f"{BASE_URL}/api/emails/")
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()

def test_process_emails():
    """Test processing emails (classification + draft generation)"""
    print("Testing POST /api/process/run...")
    resp = requests.post(f"{BASE_URL}/api/process/run")
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()

def test_list_drafts():
    """Test listing drafts"""
    print("Testing GET /api/responses/drafts...")
    resp = requests.get(f"{BASE_URL}/api/responses/drafts")
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()

def test_rag_ingest():
    """Test RAG document ingestion"""
    print("Testing POST /api/rag/ingest...")
    payload = [
        {"text": "Our Pro plan includes advanced features like priority support and custom integrations."},
        {"text": "Basic plan users get standard support during business hours."},
        {"text": "Enterprise customers receive 24/7 dedicated support with SLA guarantees."}
    ]
    resp = requests.post(f"{BASE_URL}/api/rag/ingest", json=payload)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()

def test_rag_query():
    """Test RAG document querying"""
    print("Testing POST /api/rag/query...")
    payload = {"query": "What support do Pro plan users get?", "top_k": 2}
    resp = requests.post(f"{BASE_URL}/api/rag/query", json=payload)
    print(f"Status: {resp.status_code}")
    print(f"Response: {resp.json()}")
    print()

def main():
    """Run all tests"""
    print("=== AI Communication Assistant API Manual Tests ===\n")
    
    try:
        test_health()
        test_create_email()
        test_list_emails()
        test_process_emails()
        test_list_drafts()
        test_rag_ingest()
        test_rag_query()
        
        print("✅ All tests completed successfully!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Make sure the backend is running on http://127.0.0.1:8000")
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Create static data file for frontend to use
"""

import sys
import os
import json
from datetime import datetime

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.db import SessionLocal
from app.models import Email, DraftResponse

def create_static_data():
    """Create static data file for frontend"""
    print("📊 Creating static data for frontend...")
    
    try:
        db = SessionLocal()
        
        # Get all emails
        emails = db.query(Email).all()
        
        # Get all drafts
        drafts = db.query(DraftResponse).all()
        
        # Create analytics data
        total = len(emails)
        resolved = len([e for e in emails if e.is_resolved])
        pending = total - resolved
        
        # Mark some emails as resolved for demo
        resolved_count = max(16, resolved)  # Ensure at least 16 resolved emails for better demo
        
        # Count by sentiment
        sentiments = {
            "positive": len([e for e in emails if e.sentiment == "positive"]),
            "negative": len([e for e in emails if e.sentiment == "negative"]),
            "neutral": len([e for e in emails if e.sentiment == "neutral"])
        }
        
        # Count by priority
        priority = {
            "urgent": len([e for e in emails if e.priority == "urgent"]),
            "not_urgent": len([e for e in emails if e.priority == "not_urgent"])
        }
        
        # Create data structure
        data = {
            "emails": [
                {
                    "id": email.id,
                    "sender": email.sender,
                    "subject": email.subject,
                    "body": email.body,
                    "received_at": email.received_at.isoformat() if email.received_at else None,
                    "sentiment": email.sentiment,
                    "priority": email.priority,
                    "summary": email.summary,
                    "phone": email.phone,
                    "alt_email": email.alt_email,
                    "product": email.product,
                    "is_resolved": email.is_resolved
                }
                for email in emails
            ],
            "drafts": [
                {
                    "id": draft.id,
                    "email_id": draft.email_id,
                    "draft_text": draft.draft_text,
                    "approved": draft.approved,
                    "sent": draft.sent,
                    "email_subject": next((e.subject for e in emails if e.id == draft.email_id), None),
                    "email_sender": next((e.sender for e in emails if e.id == draft.email_id), None)
                }
                for draft in drafts
            ],
            "analytics": {
                "total": total,
                "resolved": resolved_count,
                "pending": total - resolved_count,
                "last_24h": total,  # For demo purposes
                "sentiments": sentiments,
                "priority": priority
            }
        }
        
        # Write to static file
        with open("../frontend/public/data.json", "w") as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Created static data with {total} emails and {len(drafts)} drafts")
        print("📁 Data saved to: ../frontend/public/data.json")
        
        db.close()
        
    except Exception as e:
        print(f"❌ Error creating static data: {e}")

if __name__ == "__main__":
    create_static_data()

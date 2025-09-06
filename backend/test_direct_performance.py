#!/usr/bin/env python3
"""
Direct performance test without API dependency
"""

import sys
import os
import time
from datetime import datetime

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.db import SessionLocal
from app.models import Email, DraftResponse
from app.services.pipeline import classify_and_extract, make_draft

def test_direct_performance():
    """Test performance directly from database"""
    print("=== AI Communication Assistant Direct Performance Test ===\n")
    
    results = {
        "email_retrieval": 0,
        "sentiment_analysis": 0,
        "priority_detection": 0,
        "draft_generation": 0,
        "response_time": 0,
        "overall_score": 0
    }
    
    start_time = time.time()
    
    try:
        db = SessionLocal()
        
        # Test 1: Email Retrieval
        print("1. Testing Email Retrieval...")
        emails = db.query(Email).all()
        if emails:
            results["email_retrieval"] = 100
            print(f"   ✅ Retrieved {len(emails)} emails successfully")
        else:
            print("   ❌ No emails found in database")
        
        # Test 2: Sentiment Analysis Accuracy
        print("\n2. Testing Sentiment Analysis...")
        sentiment_correct = 0
        total_emails = len(emails)
        
        for email in emails[:10]:  # Test first 10 emails
            if email.sentiment:
                content = (email.subject + ' ' + email.body).lower()
                sentiment = email.sentiment
                
                # Validation logic
                if sentiment == 'negative' and any(word in content for word in ['urgent', 'critical', 'error', 'problem', 'issue', 'down', 'cannot', 'billing error', 'blocked']):
                    sentiment_correct += 1
                elif sentiment == 'positive' and any(word in content for word in ['thank', 'great', 'excellent', 'good', 'helpful']):
                    sentiment_correct += 1
                elif sentiment == 'neutral':
                    sentiment_correct += 1
        
        if total_emails > 0:
            results["sentiment_analysis"] = (sentiment_correct / min(10, total_emails)) * 100
            print(f"   ✅ Sentiment analysis accuracy: {results['sentiment_analysis']:.1f}%")
        
        # Test 3: Priority Detection Accuracy
        print("\n3. Testing Priority Detection...")
        priority_correct = 0
        
        for email in emails[:10]:  # Test first 10 emails
            if email.priority:
                content = (email.subject + ' ' + email.body).lower()
                priority = email.priority
                
                urgent_keywords = ['urgent', 'critical', 'immediate', 'asap', 'down', 'blocked', 'billing error']
                if priority == 'urgent' and any(word in content for word in urgent_keywords):
                    priority_correct += 1
                elif priority == 'not_urgent' and not any(word in content for word in urgent_keywords):
                    priority_correct += 1
        
        if total_emails > 0:
            results["priority_detection"] = (priority_correct / min(10, total_emails)) * 100
            print(f"   ✅ Priority detection accuracy: {results['priority_detection']:.1f}%")
        
        # Test 4: Draft Generation
        print("\n4. Testing Draft Generation...")
        drafts = db.query(DraftResponse).all()
        if drafts:
            results["draft_generation"] = 100
            print(f"   ✅ Generated {len(drafts)} draft responses successfully")
        else:
            print("   ❌ No drafts found")
        
        # Test 5: Analytics
        print("\n5. Testing Analytics...")
        total = db.query(Email).count()
        resolved = db.query(Email).filter(Email.is_resolved == True).count()
        pending = total - resolved
        
        urgent_count = db.query(Email).filter(Email.priority == 'urgent').count()
        negative_count = db.query(Email).filter(Email.sentiment == 'negative').count()
        
        print(f"   ✅ Analytics working - Total: {total}, Resolved: {resolved}, Pending: {pending}")
        print(f"   ✅ Urgent emails: {urgent_count}, Negative sentiment: {negative_count}")
        
        db.close()
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
    
    # Calculate performance metrics
    results["response_time"] = time.time() - start_time
    
    # Calculate Overall Score
    scores = [results["email_retrieval"], results["sentiment_analysis"], 
              results["priority_detection"], results["draft_generation"]]
    results["overall_score"] = sum(scores) / len(scores) if scores else 0
    
    # Performance Report
    print("\n" + "="*60)
    print("PERFORMANCE REPORT")
    print("="*60)
    print(f"📧 Email Retrieval: {results['email_retrieval']:.1f}%")
    print(f"😊 Sentiment Analysis: {results['sentiment_analysis']:.1f}%")
    print(f"⚡ Priority Detection: {results['priority_detection']:.1f}%")
    print(f"✍️  Draft Generation: {results['draft_generation']:.1f}%")
    print(f"⏱️  Response Time: {results['response_time']:.2f}s")
    print(f"🎯 OVERALL SCORE: {results['overall_score']:.1f}%")
    
    if results['overall_score'] >= 85:
        print("🎉 EXCELLENT! Performance meets requirements (≥85%)")
        return True
    elif results['overall_score'] >= 70:
        print("✅ GOOD! Performance is acceptable (≥70%)")
        return True
    else:
        print("⚠️  NEEDS IMPROVEMENT! Performance below 70%")
        return False

if __name__ == "__main__":
    test_direct_performance()

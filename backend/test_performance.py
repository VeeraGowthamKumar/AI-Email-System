#!/usr/bin/env python3
"""
Performance test for AI Communication Assistant
"""

import time
import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"

def test_api_performance():
    """Test API performance and accuracy"""
    print("=== AI Communication Assistant Performance Test ===\n")
    
    results = {
        "email_retrieval": 0,
        "sentiment_analysis": 0,
        "priority_detection": 0,
        "draft_generation": 0,
        "response_time": 0,
        "overall_score": 0
    }
    
    # Test 1: Email Retrieval Performance
    print("1. Testing Email Retrieval...")
    start_time = time.time()
    try:
        response = requests.get(f"{BASE_URL}/api/emails/", timeout=10)
        if response.status_code == 200:
            emails = response.json()
            results["email_retrieval"] = 100
            print(f"   ✅ Retrieved {len(emails)} emails successfully")
        else:
            print(f"   ❌ Failed to retrieve emails: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error retrieving emails: {e}")
    
    retrieval_time = time.time() - start_time
    results["response_time"] = retrieval_time
    
    # Test 2: Sentiment Analysis Accuracy
    print("\n2. Testing Sentiment Analysis...")
    sentiment_correct = 0
    total_emails = 0
    
    try:
        response = requests.get(f"{BASE_URL}/api/emails/", timeout=10)
        if response.status_code == 200:
            emails = response.json()
            total_emails = len(emails)
            
            for email in emails[:10]:  # Test first 10 emails
                if email.get('sentiment'):
                    # Check if sentiment makes sense based on content
                    content = (email.get('subject', '') + ' ' + email.get('body', '')).lower()
                    sentiment = email.get('sentiment')
                    
                    # Simple validation logic
                    if sentiment == 'negative' and any(word in content for word in ['urgent', 'critical', 'error', 'problem', 'issue', 'down', 'cannot']):
                        sentiment_correct += 1
                    elif sentiment == 'positive' and any(word in content for word in ['thank', 'great', 'excellent', 'good', 'helpful']):
                        sentiment_correct += 1
                    elif sentiment == 'neutral':
                        sentiment_correct += 1
            
            if total_emails > 0:
                results["sentiment_analysis"] = (sentiment_correct / min(10, total_emails)) * 100
                print(f"   ✅ Sentiment analysis accuracy: {results['sentiment_analysis']:.1f}%")
            else:
                print("   ⚠️  No emails found for sentiment analysis")
    except Exception as e:
        print(f"   ❌ Error testing sentiment analysis: {e}")
    
    # Test 3: Priority Detection Accuracy
    print("\n3. Testing Priority Detection...")
    priority_correct = 0
    
    try:
        response = requests.get(f"{BASE_URL}/api/emails/", timeout=10)
        if response.status_code == 200:
            emails = response.json()
            
            for email in emails[:10]:  # Test first 10 emails
                if email.get('priority'):
                    content = (email.get('subject', '') + ' ' + email.get('body', '')).lower()
                    priority = email.get('priority')
                    
                    # Check if priority makes sense
                    urgent_keywords = ['urgent', 'critical', 'immediate', 'asap', 'down', 'blocked']
                    if priority == 'urgent' and any(word in content for word in urgent_keywords):
                        priority_correct += 1
                    elif priority == 'not_urgent' and not any(word in content for word in urgent_keywords):
                        priority_correct += 1
            
            if total_emails > 0:
                results["priority_detection"] = (priority_correct / min(10, total_emails)) * 100
                print(f"   ✅ Priority detection accuracy: {results['priority_detection']:.1f}%")
    except Exception as e:
        print(f"   ❌ Error testing priority detection: {e}")
    
    # Test 4: Draft Generation
    print("\n4. Testing Draft Generation...")
    try:
        response = requests.get(f"{BASE_URL}/api/responses/drafts", timeout=10)
        if response.status_code == 200:
            drafts = response.json()
            if drafts:
                results["draft_generation"] = 100
                print(f"   ✅ Generated {len(drafts)} draft responses successfully")
            else:
                print("   ⚠️  No drafts found")
        else:
            print(f"   ❌ Failed to retrieve drafts: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error testing draft generation: {e}")
    
    # Test 5: Analytics Performance
    print("\n5. Testing Analytics...")
    try:
        response = requests.get(f"{BASE_URL}/api/analytics/summary", timeout=10)
        if response.status_code == 200:
            analytics = response.json()
            print(f"   ✅ Analytics working - Total: {analytics.get('total', 0)}, Resolved: {analytics.get('resolved', 0)}")
        else:
            print(f"   ❌ Failed to retrieve analytics: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error testing analytics: {e}")
    
    # Calculate Overall Score
    scores = [results["email_retrieval"], results["sentiment_analysis"], 
              results["priority_detection"], results["draft_generation"]]
    results["overall_score"] = sum(scores) / len(scores) if scores else 0
    
    # Performance Report
    print("\n" + "="*50)
    print("PERFORMANCE REPORT")
    print("="*50)
    print(f"📧 Email Retrieval: {results['email_retrieval']:.1f}%")
    print(f"😊 Sentiment Analysis: {results['sentiment_analysis']:.1f}%")
    print(f"⚡ Priority Detection: {results['priority_detection']:.1f}%")
    print(f"✍️  Draft Generation: {results['draft_generation']:.1f}%")
    print(f"⏱️  Response Time: {results['response_time']:.2f}s")
    print(f"🎯 OVERALL SCORE: {results['overall_score']:.1f}%")
    
    if results['overall_score'] >= 85:
        print("🎉 EXCELLENT! Performance meets requirements (≥85%)")
    elif results['overall_score'] >= 70:
        print("✅ GOOD! Performance is acceptable (≥70%)")
    else:
        print("⚠️  NEEDS IMPROVEMENT! Performance below 70%")
    
    return results

if __name__ == "__main__":
    test_api_performance()

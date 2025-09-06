#!/usr/bin/env python3
"""
Success Rate Test for AI-Powered Communication Assistant
Tests sentiment analysis, urgency detection, and information extraction accuracy
"""

import json
from datetime import datetime
from app.services.nlp import simple_sentiment, is_urgent, extract_info
from app.services.llm import build_prompt, generate_reply

# Test dataset from user
TEST_DATA = [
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
        "sentiment": "negative",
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

# Expected results based on manual analysis
EXPECTED_RESULTS = {
    # Sentiment Analysis
    "sentiment": {
        "positive": [],  # No positive emails in dataset
        "negative": [
            "eve@startup.io:Question: integration with API",  # "cannot", "doesn't seem to work"
            "diana@client.co:Help required with account verification",  # "billing error", "immediate correction"
            "alice@example.com:Urgent request: system access blocked",  # "unable to log in"
            "eve@startup.io:Question: integration with API",  # "cannot", "doesn't seem to work"
            "alice@example.com:Critical help needed for downtime",  # "unable to log in"
            "diana@client.co:Help required with account verification",  # "billing error", "immediate correction"
            "diana@client.co:Support needed for login issue",  # "facing issues", "never arrived"
            "alice@example.com:General query about subscription",  # "servers are down", "critical"
            "alice@example.com:Help required with account verification",  # "servers are down", "critical"
            "alice@example.com:Query about product pricing",  # "billing error", "immediate correction"
            "alice@example.com:General query about subscription",  # "facing issues", "never arrived"
            "alice@example.com:Immediate support needed for billing error",  # "cannot", "doesn't seem to work"
            "charlie@partner.org:Help required with account verification",  # "urgent", "completely inaccessible"
            "eve@startup.io:Query about product pricing",  # "servers are down", "critical"
            "bob@customer.com:Urgent request: system access blocked"  # "cannot", "doesn't seem to work"
        ],
        "neutral": [
            "eve@startup.io:Help required with account verification",  # General inquiry
            "diana@client.co:General query about subscription",  # General inquiry
            "eve@startup.io:Immediate support needed for billing error",  # General inquiry
            "alice@example.com:Help required with account verification",  # General inquiry
            "diana@client.co:Support needed for login issue",  # General inquiry
            "diana@client.co:Request for refund process clarification"  # General inquiry
        ]
    },
    # Urgency Detection
    "urgency": {
        "urgent": [
            "eve@startup.io:Immediate support needed for billing error",  # "immediate"
            "alice@example.com:Urgent request: system access blocked",  # "urgent"
            "alice@example.com:Critical help needed for downtime",  # "critical"
            "diana@client.co:Help required with account verification",  # "immediate correction"
            "alice@example.com:General query about subscription",  # "critical"
            "eve@startup.io:Critical help needed for downtime",  # "critical"
            "alice@example.com:Query about product pricing",  # "immediate correction"
            "charlie@partner.org:Help required with account verification",  # "urgent"
            "eve@startup.io:Query about product pricing",  # "critical"
            "bob@customer.com:Urgent request: system access blocked"  # "urgent"
        ],
        "not_urgent": [
            "eve@startup.io:Help required with account verification",
            "diana@client.co:General query about subscription",
            "eve@startup.io:Question: integration with API",
            "eve@startup.io:Question: integration with API",
            "diana@client.co:Support needed for login issue",
            "alice@example.com:Help required with account verification",
            "diana@client.co:Request for refund process clarification"
        ]
    }
}

def test_sentiment_analysis():
	"""Test sentiment analysis accuracy"""
	correct = 0
	total = 0
	results = []
	
	for email in TEST_DATA:
		email_id = f"{email['sender']}:{email['subject']}"
		predicted = simple_sentiment(email['body'], email['subject'])
		
		# Determine expected sentiment
		expected = None
		for sentiment, emails in EXPECTED_RESULTS["sentiment"].items():
			if email_id in emails:
				expected = sentiment
				break
		
		if expected:
			total += 1
			if predicted == expected:
				correct += 1
				status = "✅ CORRECT"
			else:
				status = "❌ WRONG"
		else:
			status = "⚠️ NO EXPECTATION"
			
		results.append({
			"email": email_id,
			"body_preview": email['body'][:50] + "...",
			"predicted": predicted,
			"expected": expected,
			"status": status
		})
	
	accuracy = (correct / total) * 100 if total > 0 else 0
	return accuracy, results

def test_urgency_detection():
	"""Test urgency detection accuracy"""
	correct = 0
	total = 0
	results = []
	
	for email in TEST_DATA:
		email_id = f"{email['sender']}:{email['subject']}"
		predicted = is_urgent(email['body'], email['subject'])
		
		# Determine expected urgency
		expected = None
		for urgency, emails in EXPECTED_RESULTS["urgency"].items():
			if email_id in emails:
				expected = urgency
				break
		
		if expected:
			total += 1
			if predicted == expected:
				correct += 1
				status = "✅ CORRECT"
			else:
				status = "❌ WRONG"
		else:
			status = "⚠️ NO EXPECTATION"
			
		results.append({
			"email": email_id,
			"subject": email['subject'],
			"predicted": predicted,
			"expected": expected,
			"status": status
		})
	
	accuracy = (correct / total) * 100 if total > 0 else 0
	return accuracy, results

def test_information_extraction():
    """Test information extraction accuracy"""
    results = []
    
    for email in TEST_DATA:
        extracted = extract_info(email['body'])
        results.append({
            "email": f"{email['sender']}:{email['subject']}",
            "body_preview": email['body'][:50] + "...",
            "extracted": extracted
        })
    
    return results

def test_response_generation():
    """Test response generation quality"""
    results = []
    
    for email in TEST_DATA:
        sentiment = simple_sentiment(email['body'])
        urgency = is_urgent(email['body'])
        extracted = extract_info(email['body'])
        
        prompt = build_prompt(email['body'], sentiment, urgency, extracted, [])
        response = generate_reply(prompt)
        
        results.append({
            "email": f"{email['sender']}:{email['subject']}",
            "sentiment": sentiment,
            "urgency": urgency,
            "response_length": len(response),
            "has_acknowledgment": "understand" in response.lower() or "concern" in response.lower(),
            "has_next_steps": "next steps" in response.lower() or "investigate" in response.lower()
        })
    
    return results

def main():
    print("🚀 AI-Powered Communication Assistant - Success Rate Test")
    print("=" * 60)
    
    # Test 1: Sentiment Analysis
    print("\n📊 TEST 1: Sentiment Analysis")
    print("-" * 40)
    sentiment_acc, sentiment_results = test_sentiment_analysis()
    print(f"Accuracy: {sentiment_acc:.1f}%")
    
    # Test 2: Urgency Detection
    print("\n🚨 TEST 2: Urgency Detection")
    print("-" * 40)
    urgency_acc, urgency_results = test_urgency_detection()
    print(f"Accuracy: {urgency_acc:.1f}%")
    
    # Test 3: Information Extraction
    print("\n🔍 TEST 3: Information Extraction")
    print("-" * 40)
    extraction_results = test_information_extraction()
    
    # Test 4: Response Generation
    print("\n✍️ TEST 4: Response Generation")
    print("-" * 40)
    response_results = test_response_generation()
    
    # Calculate Overall Success Rate
    overall_acc = (sentiment_acc + urgency_acc) / 2
    
    print("\n" + "=" * 60)
    print(f"🎯 OVERALL SUCCESS RATE: {overall_acc:.1f}%")
    print("=" * 60)
    
    if overall_acc >= 85:
        print("✅ SUCCESS: Meets target of 85%+ accuracy!")
    else:
        print("❌ NEEDS IMPROVEMENT: Below target of 85% accuracy")
        print(f"   Current: {overall_acc:.1f}% | Target: 85%")
    
    # Detailed Results
    print("\n📋 DETAILED RESULTS:")
    print("\nSentiment Analysis Results:")
    for result in sentiment_results[:5]:  # Show first 5
        print(f"  {result['status']} {result['email']} -> {result['predicted']}")
    
    print("\nUrgency Detection Results:")
    for result in urgency_results[:5]:  # Show first 5
        print(f"  {result['status']} {result['email']} -> {result['predicted']}")
    
    # Recommendations
    print("\n💡 RECOMMENDATIONS:")
    if sentiment_acc < 85:
        print(f"  - Improve sentiment analysis (current: {sentiment_acc:.1f}%)")
        print("  - Add more context-aware sentiment detection")
        print("  - Consider using pre-trained models")
    
    if urgency_acc < 85:
        print(f"  - Improve urgency detection (current: {urgency_acc:.1f}%)")
        print("  - Expand urgency keyword list")
        print("  - Add context-based urgency scoring")
    
    if overall_acc >= 85:
        print("  - System is performing well!")
        print("  - Consider adding more sophisticated NLP models")
        print("  - Implement continuous learning from user feedback")

if __name__ == "__main__":
    main()

import re
from typing import Dict

SENTIMENT_LEXICON = {
	"positive": ["thank", "great", "appreciate", "love", "helpful", "good", "excellent"],
	"negative": ["angry", "frustrated", "bad", "issue", "problem", "cannot", "can't", "urgent", "immediately", "critical", "unable", "error", "down", "blocked", "never arrived", "doesn't seem to work"],
}

URGENCY_KEYWORDS = ["urgent", "immediately", "asap", "critical", "cannot access", "down", "blocked", "urgent", "critical", "immediate correction", "completely inaccessible"]

def simple_sentiment(text: str, subject: str = "") -> str:
	"""Improved sentiment analysis considering both body and subject"""
	lower_text = text.lower()
	lower_subject = subject.lower()
	
	# Check for positive indicators first
	pos = sum(k in lower_text for k in SENTIMENT_LEXICON["positive"])
	pos += sum(k in lower_subject for k in SENTIMENT_LEXICON["positive"])
	
	# Check for negative indicators
	neg = sum(k in lower_text for k in SENTIMENT_LEXICON["negative"])
	neg += sum(k in lower_subject for k in SENTIMENT_LEXICON["negative"])
	
	# More nuanced classification
	if neg > pos and neg >= 2:  # Require at least 2 negative indicators
		return "negative"
	elif pos > neg and pos >= 1:
		return "positive"
	elif neg == 1 and pos == 0:  # Single negative indicator
		return "negative"
	else:
		return "neutral"

def is_urgent(text: str, subject: str = "") -> str:
	"""Improved urgency detection considering both body and subject"""
	lower_text = text.lower()
	lower_subject = subject.lower()
	
	# Check both subject and body for urgency
	text_urgent = any(k in lower_text for k in URGENCY_KEYWORDS)
	subject_urgent = any(k in lower_subject for k in URGENCY_KEYWORDS)
	
	if text_urgent or subject_urgent:
		return "urgent"
	return "not_urgent"

PHONE_RE = re.compile(r"(\+?\d[\d\-\s]{7,}\d)")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def extract_info(text: str) -> Dict[str, str | None]:
	phones = PHONE_RE.findall(text)
	emails = EMAIL_RE.findall(text)
	product = None
	for kw in ["plan", "subscription", "pro", "enterprise", "basic", "starter", "crm", "api", "integration"]:
		if kw in text.lower():
			product = kw
			break
	return {
		"phone": phones[0] if phones else None,
		"alt_email": emails[0] if emails else None,
		"product": product,
	}

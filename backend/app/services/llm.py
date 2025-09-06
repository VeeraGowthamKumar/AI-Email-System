from typing import List, Optional
import os
import requests
from ..settings import get_settings


def build_prompt(body: str, sentiment: str, priority: str, extracted: dict, context_docs: List[str]) -> str:
	prefix = "You are a helpful, empathetic support assistant."
	ctx = "\n\n".join(context_docs) if context_docs else ""
	info = []
	for k, v in extracted.items():
		if v:
			info.append(f"{k}: {v}")
	info_str = "\n".join(info)
	return (
		f"{prefix}\nSentiment: {sentiment}; Priority: {priority}\n"
		f"Relevant info:\n{info_str}\n\nContext:\n{ctx}\n\n"
		f"Email:\n{body}\n\n"
		"Compose a professional, concise reply acknowledging user emotion if negative, include next steps, and reference any product mentioned."
	)


def generate_reply(prompt: str) -> str:
	settings = get_settings()
	api_key = settings.OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
	model = settings.OPENAI_MODEL
	if not api_key:
		# deterministic fallback if no API key is configured
		return (
			"Hello,\n\nThank you for reaching out. We understand your concern and are here to help. "
			"Based on your message, here are the next steps:\n"
			"1) We will investigate and get back to you shortly.\n"
			"2) If you can, please share any additional details (screenshots, error messages).\n\n"
			"Best regards,\nSupport Team"
		)

	# Use OpenAI-compatible Chat Completions API
	try:
		resp = requests.post(
			"https://api.openai.com/v1/chat/completions",
			headers={
				"Authorization": f"Bearer {api_key}",
				"Content-Type": "application/json",
			},
			json={
				"model": model,
				"messages": [
					{"role": "system", "content": "You are a helpful, empathetic support assistant."},
					{"role": "user", "content": prompt},
				],
				"temperature": 0.2,
				"max_tokens": 400,
			},
			timeout=30,
		)
		data = resp.json() if resp.status_code == 200 else {}
		content = (((data.get("choices") or [{}])[0].get("message") or {}).get("content")) or ""
		return content.strip() or "Thank you for your email. We'll get back to you shortly."
	except Exception:
		return "Thank you for your email. We'll get back to you shortly."

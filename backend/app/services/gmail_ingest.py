from __future__ import annotations

import base64
import datetime
from typing import Any, Dict, List, Optional

import requests

from .email_ingest import subject_matches


def _decode_base64url(data: str) -> str:
	try:
		# Gmail uses base64url without padding
		padding = '=' * (-len(data) % 4)
		return base64.urlsafe_b64decode(data + padding).decode(errors="ignore")
	except Exception:
		return ""


def _extract_plain_text_from_payload(payload: Dict[str, Any]) -> str:
	if not payload:
		return ""
	# If single-part
	if payload.get("mimeType", "").startswith("text/") and payload.get("body", {}).get("data"):
		return _decode_base64url(payload["body"].get("data", ""))
	# If multipart
	for part in (payload.get("parts") or []):
		mime = part.get("mimeType", "")
		if mime.startswith("text/") and part.get("body", {}).get("data"):
			return _decode_base64url(part["body"].get("data", ""))
	return ""


def _get_header(headers: List[Dict[str, str]], name: str) -> Optional[str]:
	for h in headers or []:
		if h.get("name", "").lower() == name.lower():
			return h.get("value")
	return None


def fetch_gmail_messages(access_token: str, query: str = "is:unread") -> List[Dict[str, Any]]:
	"""Fetch unread Gmail messages via Gmail REST API using an OAuth access token.

	Returns a list of dicts: {message_id, sender, subject, body, received_at}
	Only includes messages whose subject matches support terms via subject_matches.
	"""
	headers = {"Authorization": f"Bearer {access_token}"}
	base_url = "https://gmail.googleapis.com/gmail/v1/users/me"

	results: List[Dict[str, Any]] = []
	resp = requests.get(f"{base_url}/messages", params={"q": query}, headers=headers, timeout=20)
	if resp.status_code != 200:
		return results
	data = resp.json() or {}
	for item in data.get("messages", []) or []:
		mid = item.get("id")
		if not mid:
			continue
		detail = requests.get(f"{base_url}/messages/{mid}", headers=headers, timeout=20)
		if detail.status_code != 200:
			continue
		msg = detail.json() or {}
		payload = msg.get("payload", {})
		headers_list = payload.get("headers", [])
		subject = _get_header(headers_list, "Subject") or ""
		if not subject_matches(subject):
			continue
		sender = _get_header(headers_list, "From") or ""
		date_hdr = _get_header(headers_list, "Date") or ""
		try:
			received_at = datetime.datetime.strptime(date_hdr, "%a, %d %b %Y %H:%M:%S %z") if date_hdr else datetime.datetime.now(datetime.timezone.utc)
		except Exception:
			received_at = datetime.datetime.now(datetime.timezone.utc)
		body = _extract_plain_text_from_payload(payload)
		results.append({
			"message_id": mid,
			"sender": sender,
			"subject": subject,
			"body": body,
			"received_at": received_at,
		})

	return results



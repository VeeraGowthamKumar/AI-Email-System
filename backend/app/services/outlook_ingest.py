from __future__ import annotations

import datetime
from typing import Any, Dict, List

import requests

from .email_ingest import subject_matches


def fetch_outlook_messages(access_token: str) -> List[Dict[str, Any]]:
	"""Fetch unread Outlook messages via Microsoft Graph using an OAuth access token.

	Returns a list of dicts: {message_id, sender, subject, body, received_at}
	Only includes messages whose subject matches support terms via subject_matches.
	"""
	headers = {"Authorization": f"Bearer {access_token}", "Accept": "application/json"}
	# Filter unread mail only; order by receivedDateTime desc
	url = "https://graph.microsoft.com/v1.0/me/messages?$filter=isRead eq false&$orderby=receivedDateTime desc&$top=50"
	resp = requests.get(url, headers=headers, timeout=20)
	results: List[Dict[str, Any]] = []
	if resp.status_code != 200:
		return results
	data = resp.json() or {}
	for it in data.get("value", []) or []:
		subject = it.get("subject") or ""
		if not subject_matches(subject):
			continue
		message_id = it.get("id")
		sender = (it.get("from", {}) or {}).get("emailAddress", {}).get("address", "")
		# Try uniqueBody or bodyPreview; fallback to body.content
		body = (it.get("uniqueBody", {}) or {}).get("content", "") or it.get("bodyPreview", "") or (it.get("body", {}) or {}).get("content", "")
		# receivedDateTime example: 2024-05-05T12:34:56Z
		date_str = it.get("receivedDateTime")
		try:
			received_at = datetime.datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc) if date_str else datetime.datetime.now(datetime.timezone.utc)
		except Exception:
			received_at = datetime.datetime.now(datetime.timezone.utc)
		results.append({
			"message_id": message_id,
			"sender": sender,
			"subject": subject,
			"body": body,
			"received_at": received_at,
		})
	return results



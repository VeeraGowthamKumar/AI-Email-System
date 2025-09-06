from imapclient import IMAPClient
from email.parser import BytesParser
from email.policy import default
from datetime import datetime
from typing import Iterable, Dict, Any, List
import re

FILTER_TERMS = ["support", "query", "request", "help"]


def subject_matches(subject: str) -> bool:
	if not subject:
		return False
	s = subject.lower()
	return any(term in s for term in FILTER_TERMS)


def extract_plain_text(msg) -> str:
	if msg.is_multipart():
		for part in msg.walk():
			ctype = part.get_content_type()
			if ctype == "text/plain":
				return part.get_payload(decode=True).decode(errors="ignore")
	return (msg.get_payload(decode=True) or b"").decode(errors="ignore")


def fetch_emails(host: str, username: str, password: str, ssl: bool = True, folder: str = "INBOX") -> List[Dict[str, Any]]:
	results: List[Dict[str, Any]] = []
	with IMAPClient(host, ssl=ssl) as server:
		server.login(username, password)
		server.select_folder(folder)
		uids = server.search(["UNSEEN"])  # adjust as needed
		for uid, data in server.fetch(uids, [b'RFC822', b'ENVELOPE']).items():
			msg = BytesParser(policy=default).parsebytes(data[b'RFC822'])
			subject = msg.get("subject", "")
			if not subject_matches(subject):
				continue
			sender = msg.get("from")
			body = extract_plain_text(msg)
			date_hdr = msg.get("date")
			received_at = datetime.now() if not date_hdr else datetime.strptime(str(msg["date"]), "%a, %d %b %Y %H:%M:%S %z") if "+" in str(msg["date"]) or "-" in str(msg["date"]) else datetime.now()
			results.append({
				"message_id": msg.get("Message-ID"),
				"sender": sender,
				"subject": subject,
				"body": body,
				"received_at": received_at,
			})
	return results

from __future__ import annotations

import smtplib
from email.mime.text import MIMEText
from typing import Optional

from ..settings import get_settings


def send_email(to_address: str, subject: str, body: str) -> bool:
	settings = get_settings()
	if not (settings.SMTP_HOST and settings.SMTP_FROM and settings.SMTP_USER and settings.SMTP_PASSWORD):
		return False

	msg = MIMEText(body)
	msg["Subject"] = subject
	msg["From"] = settings.SMTP_FROM
	msg["To"] = to_address

	try:
		with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
			if settings.SMTP_TLS:
				server.starttls()
			server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
			server.send_message(msg)
		return True
	except Exception:
		return False



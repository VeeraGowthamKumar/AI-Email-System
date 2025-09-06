from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class EmailCreate(BaseModel):
	message_id: Optional[str] = None
	sender: EmailStr
	subject: str
	body: str
	received_at: datetime


class EmailOut(BaseModel):
	id: int
	message_id: Optional[str] = None
	sender: EmailStr
	subject: str
	body: str
	received_at: datetime
	sentiment: Optional[str] = None
	priority: Optional[str] = None
	summary: Optional[str] = None
	phone: Optional[str] = None
	alt_email: Optional[EmailStr] = None
	product: Optional[str] = None
	is_resolved: bool

	class Config:
		from_attributes = True


class DraftCreate(BaseModel):
	email_id: int
	draft_text: str


class DraftOut(BaseModel):
	id: int
	email_id: int
	draft_text: str
	approved: bool
	sent: bool
	# extra fields for easier UI
	email_subject: Optional[str] = None
	email_sender: Optional[EmailStr] = None

	class Config:
		from_attributes = True


# Ingest request payloads for OAuth-based providers
class GmailIngestRequest(BaseModel):
	access_token: str
	query: str = "is:unread"


class OutlookIngestRequest(BaseModel):
	access_token: str
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean
from sqlalchemy.sql import func
from .db import Base


class Email(Base):
	__tablename__ = "emails"

	id = Column(Integer, primary_key=True, index=True)
	message_id = Column(String, unique=True, index=True, nullable=True)
	sender = Column(String, index=True)
	subject = Column(String, index=True)
	body = Column(Text)
	received_at = Column(DateTime, index=True)

	sentiment = Column(String, index=True)  # positive / negative / neutral
	priority = Column(String, index=True)   # urgent / not_urgent
	summary = Column(Text, nullable=True)

	phone = Column(String, nullable=True)
	alt_email = Column(String, nullable=True)
	product = Column(String, nullable=True)

	is_resolved = Column(Boolean, default=False)
	created_at = Column(DateTime, server_default=func.now())
	updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())


class DraftResponse(Base):
	__tablename__ = "draft_responses"

	id = Column(Integer, primary_key=True, index=True)
	email_id = Column(Integer, index=True)
	draft_text = Column(Text)
	approved = Column(Boolean, default=False)
	sent = Column(Boolean, default=False)
	created_at = Column(DateTime, server_default=func.now())
	updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

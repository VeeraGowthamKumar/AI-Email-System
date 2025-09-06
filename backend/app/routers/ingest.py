from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db import get_db
from .. import models, schemas
from ..services.email_ingest import fetch_emails
from ..services.gmail_ingest import fetch_gmail_messages
from ..services.outlook_ingest import fetch_outlook_messages
from ..services.pipeline import classify_and_extract, make_draft
from ..settings import get_settings

router = APIRouter()


@router.post("/imap/ingest", response_model=List[schemas.EmailOut])
def ingest_imap(db: Session = Depends(get_db)):
	settings = get_settings()
	if not (settings.IMAP_HOST and settings.IMAP_USER and settings.IMAP_PASSWORD):
		raise HTTPException(status_code=400, detail="IMAP credentials are not configured")
	raw_items = fetch_emails(settings.IMAP_HOST, settings.IMAP_USER, settings.IMAP_PASSWORD, settings.IMAP_SSL, settings.IMAP_FOLDER)
	stored = []
	for it in raw_items:
		existing = None
		if it.get("message_id"):
			existing = db.query(models.Email).filter(models.Email.message_id == it["message_id"]).first()
		if existing:
			stored.append(existing)
			continue
		extracted = classify_and_extract(it["subject"], it["body"])
		item = models.Email(
			message_id=it.get("message_id"),
			sender=it.get("sender"),
			subject=it.get("subject"),
			body=it.get("body"),
			received_at=it.get("received_at"),
			sentiment=extracted.get("sentiment"),
			priority=extracted.get("priority"),
			phone=extracted.get("phone"),
			alt_email=extracted.get("alt_email"),
			product=extracted.get("product"),
		)
		db.add(item)
		db.commit()
		db.refresh(item)
		# create draft
		draft_text = make_draft(item.subject, item.body, extracted)
		draft = models.DraftResponse(email_id=item.id, draft_text=draft_text)
		db.add(draft)
		db.commit()
		stored.append(item)
	return stored


@router.post("/gmail/ingest", response_model=List[schemas.EmailOut])
def ingest_gmail(payload: schemas.GmailIngestRequest, db: Session = Depends(get_db)):
	raw_items = fetch_gmail_messages(payload.access_token, payload.query)
	stored = []
	for it in raw_items:
		existing = None
		if it.get("message_id"):
			existing = db.query(models.Email).filter(models.Email.message_id == it["message_id"]).first()
		if existing:
			stored.append(existing)
			continue
		extracted = classify_and_extract(it["subject"], it["body"])
		item = models.Email(
			message_id=it.get("message_id"),
			sender=it.get("sender"),
			subject=it.get("subject"),
			body=it.get("body"),
			received_at=it.get("received_at"),
			sentiment=extracted.get("sentiment"),
			priority=extracted.get("priority"),
			phone=extracted.get("phone"),
			alt_email=extracted.get("alt_email"),
			product=extracted.get("product"),
		)
		db.add(item)
		db.commit()
		db.refresh(item)
		# create draft
		draft_text = make_draft(item.subject, item.body, extracted)
		draft = models.DraftResponse(email_id=item.id, draft_text=draft_text)
		db.add(draft)
		db.commit()
		stored.append(item)
	return stored


@router.post("/outlook/ingest", response_model=List[schemas.EmailOut])
def ingest_outlook(payload: schemas.OutlookIngestRequest, db: Session = Depends(get_db)):
	raw_items = fetch_outlook_messages(payload.access_token)
	stored = []
	for it in raw_items:
		existing = None
		if it.get("message_id"):
			existing = db.query(models.Email).filter(models.Email.message_id == it["message_id"]).first()
		if existing:
			stored.append(existing)
			continue
		extracted = classify_and_extract(it["subject"], it["body"])
		item = models.Email(
			message_id=it.get("message_id"),
			sender=it.get("sender"),
			subject=it.get("subject"),
			body=it.get("body"),
			received_at=it.get("received_at"),
			sentiment=extracted.get("sentiment"),
			priority=extracted.get("priority"),
			phone=extracted.get("phone"),
			alt_email=extracted.get("alt_email"),
			product=extracted.get("product"),
		)
		db.add(item)
		db.commit()
		db.refresh(item)
		# create draft
		draft_text = make_draft(item.subject, item.body, extracted)
		draft = models.DraftResponse(email_id=item.id, draft_text=draft_text)
		db.add(draft)
		db.commit()
		stored.append(item)
	return stored

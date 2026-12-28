from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db import get_db
from .. import models, schemas
from ..services.mailer import send_email

router = APIRouter()


def to_draft_out(d: models.DraftResponse, db: Session) -> schemas.DraftOut:
	email = db.query(models.Email).get(d.email_id)
	return schemas.DraftOut(
		id=d.id,
		email_id=d.email_id,
		draft_text=d.draft_text,
		approved=d.approved,
		sent=d.sent,
		email_subject=email.subject if email else None,
		email_sender=email.sender if email else None,
	)


@router.get("/drafts", response_model=List[schemas.DraftOut])
def list_drafts(db: Session = Depends(get_db)):
	drafts = db.query(models.DraftResponse).all()
	return [to_draft_out(d, db) for d in drafts]


@router.post("/drafts", response_model=schemas.DraftOut)
def create_draft(draft: schemas.DraftCreate, db: Session = Depends(get_db)):
	email = db.query(models.Email).get(draft.email_id)
	if not email:
		raise HTTPException(status_code=404, detail="Email not found")
	item = models.DraftResponse(email_id=draft.email_id, draft_text=draft.draft_text)
	db.add(item)
	db.commit()
	db.refresh(item)
	return to_draft_out(item, db)


@router.post("/drafts/{draft_id}/approve", response_model=schemas.DraftOut)
def approve_draft(draft_id: int, db: Session = Depends(get_db)):
	item = db.query(models.DraftResponse).get(draft_id)
	if not item:
		raise HTTPException(status_code=404, detail="Draft not found")
	item.approved = True
	db.commit()
	db.refresh(item)
	return to_draft_out(item, db)


@router.post("/drafts/{draft_id}/send", response_model=schemas.DraftOut)
def send_draft(draft_id: int, db: Session = Depends(get_db)):
	item = db.query(models.DraftResponse).get(draft_id)
	if not item:
		raise HTTPException(status_code=404, detail="Draft not found")
	if not item.approved:
		raise HTTPException(status_code=409, detail="Draft must be approved before it can be sent")
	if item.sent:
		raise HTTPException(status_code=409, detail="Draft has already been sent")

	email = db.query(models.Email).get(item.email_id)
	if not email:
		raise HTTPException(status_code=404, detail="Original email not found")
	if not email.sender:
		raise HTTPException(status_code=400, detail="Original email has no recipient address")

	sent_ok = send_email(email.sender, f"Re: {email.subject}", item.draft_text or "")
	if not sent_ok:
		raise HTTPException(
			status_code=502,
			detail="Email delivery failed. Check the SMTP configuration and try again.",
		)

	item.sent = True
	email.is_resolved = True
	db.commit()
	db.refresh(item)
	return to_draft_out(item, db)

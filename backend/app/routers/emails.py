from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db import get_db
from .. import models, schemas

router = APIRouter()


@router.get("/", response_model=List[schemas.EmailOut])
def list_emails(db: Session = Depends(get_db)):
	return db.query(models.Email).order_by(models.Email.priority.desc(), models.Email.received_at.desc()).all()


@router.post("/", response_model=schemas.EmailOut)
def create_email(email: schemas.EmailCreate, db: Session = Depends(get_db)):
	existing = None
	if email.message_id:
		existing = db.query(models.Email).filter(models.Email.message_id == email.message_id).first()
	if existing:
		return existing
	item = models.Email(
		message_id=email.message_id,
		sender=email.sender,
		subject=email.subject,
		body=email.body,
		received_at=email.received_at,
	)
	db.add(item)
	db.commit()
	db.refresh(item)
	return item


@router.get("/{email_id}", response_model=schemas.EmailOut)
def get_email(email_id: int, db: Session = Depends(get_db)):
	item = db.query(models.Email).get(email_id)
	if not item:
		raise HTTPException(status_code=404, detail="Email not found")
	return item


@router.patch("/{email_id}", response_model=schemas.EmailOut)
def update_email(email_id: int, payload: dict, db: Session = Depends(get_db)):
	item = db.query(models.Email).get(email_id)
	if not item:
		raise HTTPException(status_code=404, detail="Email not found")
	for k, v in payload.items():
		if hasattr(item, k):
			setattr(item, k, v)
	db.commit()
	db.refresh(item)
	return item

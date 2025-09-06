from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ..db import get_db
from .. import models
from ..services.pipeline import classify_and_extract, make_draft, priority_score

router = APIRouter()


@router.post("/run")
def process_all(db: Session = Depends(get_db)):
	items: List[models.Email] = db.query(models.Email).all()
	items.sort(key=lambda e: priority_score(e.priority or 'not_urgent'), reverse=True)
	processed = 0
	for it in items:
		extracted = classify_and_extract(it.subject, it.body)
		it.sentiment = extracted.get('sentiment')
		it.priority = extracted.get('priority')
		it.phone = extracted.get('phone')
		it.alt_email = extracted.get('alt_email')
		it.product = extracted.get('product')
		db.commit()
		# create or update draft
		draft = db.query(models.DraftResponse).filter(models.DraftResponse.email_id == it.id).first()
		text = make_draft(it.subject, it.body, extracted)
		if draft:
			draft.draft_text = text
		else:
			draft = models.DraftResponse(email_id=it.id, draft_text=text)
			db.add(draft)
		db.commit()
		processed += 1
	return {"processed": processed}

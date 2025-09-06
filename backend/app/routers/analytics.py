from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import get_db
from .. import models

router = APIRouter()


@router.get("/summary")
def analytics_summary(db: Session = Depends(get_db)):
	total = db.query(models.Email).count()
	resolved = db.query(models.Email).filter(models.Email.is_resolved == True).count()
	pending = total - resolved
	last_24 = db.query(models.Email).filter(models.Email.received_at != None).count()
	# Simple distributions
	sentiments = {s: db.query(models.Email).filter(models.Email.sentiment == s).count() for s in ["positive", "neutral", "negative"]}
	priority = {p: db.query(models.Email).filter(models.Email.priority == p).count() for p in ["urgent", "not_urgent"]}
	return {
		"total": total,
		"resolved": resolved,
		"pending": pending,
		"last_24h": last_24,
		"sentiments": sentiments,
		"priority": priority,
	}

from fastapi import APIRouter
from pydantic import BaseModel
from typing import List
from ..services.embeddings import simple_embedding
from ..services.rag import add_document, search

router = APIRouter()


class DocIn(BaseModel):
	text: str


@router.post("/ingest")
def ingest_docs(docs: List[DocIn]):
	for d in docs:
		e = simple_embedding(d.text)
		add_document(d.text, e)
	return {"ingested": len(docs)}


class QueryIn(BaseModel):
	query: str
	top_k: int = 3


@router.post("/query")
def query_docs(payload: QueryIn):
	e = simple_embedding(payload.query)
	return {"contexts": search(e, top_k=payload.top_k)}

from typing import List
from sqlalchemy import Column, Integer, Text
from sqlalchemy.orm import Session

from ..db import Base, SessionLocal


class VectorDoc(Base):
	__tablename__ = "vector_docs"

	id = Column(Integer, primary_key=True, index=True)
	text = Column(Text)
	# store embedding as space-separated floats for simplicity
	embedding = Column(Text)


def _serialize(vec: List[float]) -> str:
	return " ".join(f"{v:.6f}" for v in vec)


def _deserialize(s: str) -> List[float]:
	return [float(x) for x in (s or "").split()] if s else []


def add_document(text: str, embedding: List[float]) -> None:
	with SessionLocal() as db:
		db.add(VectorDoc(text=text, embedding=_serialize(embedding)))
		db.commit()


def search(embedding: List[float], top_k: int = 3) -> List[str]:
	# naive dot product similarity over all rows
	with SessionLocal() as db:
		rows = db.query(VectorDoc).all()
		def dot(a, b):
			return sum(x*y for x, y in zip(a, b))
		scored = [(dot(_deserialize(r.embedding), embedding), r.text) for r in rows]
		scored.sort(reverse=True, key=lambda x: x[0])
		return [t for _, t in scored[:top_k]]


def retrieve_context(query_embedding: List[float], top_k: int = 3) -> List[str]:
	return search(query_embedding, top_k=top_k)

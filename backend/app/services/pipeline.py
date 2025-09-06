from typing import Dict, List
from . import nlp, rag, llm
from .embeddings import simple_embedding


def classify_and_extract(subject: str, body: str) -> Dict[str, str | None]:
	text = f"{subject}\n\n{body}"
	sentiment = nlp.simple_sentiment(text)
	priority = nlp.is_urgent(text)
	extra = nlp.extract_info(text)
	return {"sentiment": sentiment, "priority": priority, **extra}


def make_draft(subject: str, body: str, extracted: Dict[str, str | None]) -> str:
	# Build embedding from subject+body and retrieve top-k contexts
	query_text = f"{subject}\n\n{body}"
	query_embedding = simple_embedding(query_text)
	context_docs: List[str] = rag.retrieve_context(query_embedding, top_k=3)
	prompt = llm.build_prompt(body, extracted.get("sentiment", "neutral"), extracted.get("priority", "not_urgent"), extracted, context_docs)
	return llm.generate_reply(prompt)


def priority_score(priority: str) -> int:
	return 1 if priority == "urgent" else 0

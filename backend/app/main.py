from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import emails, analytics, responses, ingest, rag, process
from .init_db import init_db

app = FastAPI(title="AI-Powered Communication Assistant", version="0.1.0")

app.add_middleware(
	CORSMiddleware,
	allow_origins=["*"],
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
	init_db()

# Basic endpoints
@app.get("/")
async def root():
	return {"message": "AI Communication Assistant API"}

@app.get("/health")
async def health():
	return {"status": "ok"}

# Routers
app.include_router(emails.router, prefix="/api/emails", tags=["emails"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["analytics"])
app.include_router(responses.router, prefix="/api/responses", tags=["responses"])
app.include_router(ingest.router, prefix="/api/ingest", tags=["ingest"])
app.include_router(rag.router, prefix="/api/rag", tags=["rag"])
app.include_router(process.router, prefix="/api/process", tags=["process"])

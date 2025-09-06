from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
	model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

	# App
	APP_ENV: str = "dev"
	CORS_ORIGINS: str = "*"

	# Database
	DATABASE_URL: str = "sqlite:///./assistant.db"

	# Email IMAP
	IMAP_HOST: Optional[str] = None
	IMAP_USER: Optional[str] = None
	IMAP_PASSWORD: Optional[str] = None
	IMAP_SSL: bool = True
	IMAP_FOLDER: str = "INBOX"

	# OpenAI or compatible
	OPENAI_API_KEY: Optional[str] = None
	OPENAI_MODEL: str = "gpt-4o-mini"
	# Embeddings
	EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
	VECTOR_DB_URL: Optional[str] = None

	# SMTP (optional actual sending)
	SMTP_HOST: Optional[str] = None
	SMTP_PORT: int = 587
	SMTP_USER: Optional[str] = None
	SMTP_PASSWORD: Optional[str] = None
	SMTP_TLS: bool = True
	SMTP_FROM: Optional[str] = None

	# OAuth (Gmail)
	GOOGLE_CLIENT_ID: Optional[str] = None
	GOOGLE_CLIENT_SECRET: Optional[str] = None
	GOOGLE_REDIRECT_URI: Optional[str] = None

	# OAuth (Microsoft Outlook)
	MS_CLIENT_ID: Optional[str] = None
	MS_CLIENT_SECRET: Optional[str] = None
	MS_REDIRECT_URI: Optional[str] = None



def get_settings() -> Settings:
	return Settings()  # cached by pydantic-settings

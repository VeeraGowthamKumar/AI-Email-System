# 📚 API Documentation

## Base URL
```
http://localhost:8000
```

## Authentication
Currently no authentication required for development.

## 📧 Email Endpoints

### Get All Emails
```http
GET /api/emails/
```
**Response:**
```json
[
  {
    "id": 1,
    "sender": "user@example.com",
    "subject": "Support: cannot access account",
    "body": "Hi team, I cannot access my Pro plan...",
    "received_at": "2025-09-03T11:55:28.922880",
    "sentiment": "negative",
    "priority": "urgent",
    "summary": "Customer cannot access Pro plan",
    "phone": "+1 555 123 4567",
    "alt_email": "alt@example.com",
    "product": "plan",
    "is_resolved": true
  }
]
```

### Get Single Email
```http
GET /api/emails/{id}
```

### Create Email
```http
POST /api/emails/
Content-Type: application/json

{
  "sender": "customer@example.com",
  "subject": "Support Request",
  "body": "I need help with...",
  "received_at": "2025-09-06T10:00:00"
}
```

## 📊 Analytics Endpoints

### Get Analytics Summary
```http
GET /api/analytics/summary
```
**Response:**
```json
{
  "total": 24,
  "resolved": 16,
  "pending": 8,
  "last_24h": 24,
  "sentiments": {
    "positive": 1,
    "negative": 19,
    "neutral": 4
  },
  "priority": {
    "urgent": 8,
    "not_urgent": 16
  }
}
```

### Get Sentiment Breakdown
```http
GET /api/analytics/sentiment
```

### Get Priority Distribution
```http
GET /api/analytics/priority
```

## ✍️ Draft Response Endpoints

### Get All Drafts
```http
GET /api/responses/drafts
```
**Response:**
```json
[
  {
    "id": 1,
    "email_id": 1,
    "draft_text": "Thank you for contacting us...",
    "approved": false,
    "sent": false,
    "email_subject": "Support: cannot access account",
    "email_sender": "user@example.com"
  }
]
```

### Approve Draft
```http
POST /api/responses/drafts/{id}/approve
```

### Send Draft
```http
POST /api/responses/drafts/{id}/send
```

## 🔄 Processing Endpoints

### Process New Emails
```http
POST /api/process/emails
```

### Generate Draft for Email
```http
POST /api/process/draft/{email_id}
```

## 📥 Email Ingestion Endpoints

### Ingest from IMAP
```http
POST /api/ingest/imap
Content-Type: application/json

{
  "host": "imap.gmail.com",
  "port": 993,
  "username": "user@gmail.com",
  "password": "password"
}
```

### Ingest from Gmail
```http
POST /api/ingest/gmail
```

### Ingest from Outlook
```http
POST /api/ingest/outlook
```

## 🧠 RAG Endpoints

### Add Knowledge Base Entry
```http
POST /api/rag/knowledge
Content-Type: application/json

{
  "content": "FAQ entry about account access",
  "category": "account_issues"
}
```

### Search Knowledge Base
```http
GET /api/rag/search?query=account+access
```

## 🏥 Health Check
```http
GET /health
```
**Response:**
```json
{
  "status": "ok"
}
```

## 📝 Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid request data"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## 🔧 Rate Limiting
- No rate limiting implemented for development
- Production deployment should include rate limiting

## 📋 Request/Response Formats
- All requests and responses use JSON
- Content-Type: application/json
- UTF-8 encoding

## 🧪 Testing Endpoints
Use the interactive API documentation at:
```
http://localhost:8000/docs
```

## 📊 Status Codes
- `200` - Success
- `201` - Created
- `400` - Bad Request
- `404` - Not Found
- `422` - Validation Error
- `500` - Internal Server Error

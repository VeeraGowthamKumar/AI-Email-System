import os
import tempfile
from datetime import datetime, timezone

# Configure a fresh SQLite DB for tests BEFORE importing app
_fd, tmp_path = tempfile.mkstemp(prefix="assistant_test_", suffix=".db")
os.close(_fd)
os.environ["DATABASE_URL"] = f"sqlite:///{tmp_path}"

from fastapi.testclient import TestClient
from app.main import app
from app.init_db import init_db

# Initialize the test database
init_db()

client = TestClient(app)


def test_health():
	resp = client.get("/health")
	assert resp.status_code == 200
	assert resp.json()["status"] == "ok"


def test_email_create_and_list_and_process(monkeypatch):
	# create an email
	payload = {
		"message_id": "test-1",
		"sender": "user@example.com",
		"subject": "Support: cannot access account",
		"body": "Hi team, I cannot access my Pro plan. Please help ASAP. Alt email: alt@example.com, phone +1 555 123 4567",
		"received_at": datetime.now(timezone.utc).isoformat(),
	}
	resp = client.post("/api/emails/", json=payload)
	assert resp.status_code == 200
	email_id = resp.json()["id"]

	# list
	resp = client.get("/api/emails/")
	assert resp.status_code == 200
	items = resp.json()
	assert any(e["id"] == email_id for e in items)

	# process (classify + draft)
	resp = client.post("/api/process/run")
	assert resp.status_code == 200
	assert resp.json()["processed"] >= 1

	# drafts created
	resp = client.get("/api/responses/drafts")
	assert resp.status_code == 200
	drafts = resp.json()
	assert len(drafts) >= 1
	draft_id = drafts[0]["id"]

	# approve and send; mock the SMTP service so this test never sends a real email
	monkeypatch.setattr("app.routers.responses.send_email", lambda *args, **kwargs: True)
	resp = client.post(f"/api/responses/drafts/{draft_id}/approve")
	assert resp.status_code == 200
	assert resp.json()["approved"] is True

	resp = client.post(f"/api/responses/drafts/{draft_id}/send")
	assert resp.status_code == 200
	assert resp.json()["sent"] is True



def test_send_requires_approval_and_preserves_state_when_delivery_fails(monkeypatch):
	payload = {
		"message_id": "test-send-failure",
		"sender": "customer@example.com",
		"subject": "Support request",
		"body": "Please help with my account.",
		"received_at": datetime.now(timezone.utc).isoformat(),
	}
	email_resp = client.post("/api/emails/", json=payload)
	assert email_resp.status_code == 200
	email_id = email_resp.json()["id"]

	draft_resp = client.post(
		"/api/responses/drafts",
		json={"email_id": email_id, "draft_text": "Thanks for contacting support."},
	)
	assert draft_resp.status_code == 200
	draft_id = draft_resp.json()["id"]

	# Direct API calls must not bypass the approval requirement.
	resp = client.post(f"/api/responses/drafts/{draft_id}/send")
	assert resp.status_code == 409

	client.post(f"/api/responses/drafts/{draft_id}/approve")
	monkeypatch.setattr("app.routers.responses.send_email", lambda *args, **kwargs: False)

	resp = client.post(f"/api/responses/drafts/{draft_id}/send")
	assert resp.status_code == 502

	draft_after = client.get("/api/responses/drafts").json()
	assert next(d for d in draft_after if d["id"] == draft_id)["sent"] is False

	email_after = client.get("/api/emails/").json()
	assert next(e for e in email_after if e["id"] == email_id)["is_resolved"] is False

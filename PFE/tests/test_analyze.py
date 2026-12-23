import hashlib
import hmac
import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.db import Base, get_db
from app.main import app


@pytest.fixture()
def client(tmp_path):
    db_path = Path(tmp_path) / "test.db"
    engine = create_engine(
        f"sqlite+pysqlite:///{db_path}", connect_args={"check_same_thread": False}, future=True
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


VALID_DIFF = """diff --git a/app.js b/app.js
index e69de29..4b825dc 100644
--- a/app.js
+++ b/app.js
@@ -0,0 +1,2 @@
+console.log(\"hi\");
+console.log(\"bye\");
"""


def test_analyze_valid_diff(client):
    response = client.post("/analyze", json={"diff_text": VALID_DIFF})
    assert response.status_code == 202
    payload = response.json()
    assert payload["analysis_id"]
    assert payload["status"] == "queued"
    assert payload["normalized_stats"]["files_changed"] == 1
    assert payload["normalized_stats"]["lines_added"] == 2


def test_analyze_empty_diff(client):
    response = client.post("/analyze", json={"diff_text": "   "})
    assert response.status_code == 400
    payload = response.json()
    assert payload["error_code"] == "DIFF_EMPTY"


def test_analyze_invalid_format(client):
    response = client.post("/analyze", json={"diff_text": "hello"})
    assert response.status_code == 400
    payload = response.json()
    assert payload["error_code"] == "DIFF_INVALID_FORMAT"


def test_analyze_too_large(client, monkeypatch):
    monkeypatch.setattr(settings, "max_diff_bytes", 10)
    response = client.post("/analyze", json={"diff_text": VALID_DIFF})
    assert response.status_code == 413
    payload = response.json()
    assert payload["error_code"] == "DIFF_TOO_LARGE"


def test_analyze_rename_and_deleted_flags(client):
    diff_text = """diff --git a/old.txt b/new.txt
similarity index 100%
rename from old.txt
rename to new.txt

diff --git a/dead.txt b/dead.txt
deleted file mode 100644
index 1234567..0000000
--- a/dead.txt
+++ /dev/null
@@ -1 +0,0 @@
-hello
"""
    response = client.post("/analyze", json={"diff_text": diff_text})
    assert response.status_code == 202
    payload = response.json()
    stats = payload["normalized_stats"]
    assert stats["has_renames"] is True
    assert stats["has_deletions"] is True


def test_analyze_binary_rejected(client):
    diff_text = """diff --git a/image.png b/image.png
Binary files a/image.png and b/image.png differ
"""
    response = client.post("/analyze", json={"diff_text": diff_text})
    assert response.status_code == 422
    payload = response.json()
    assert payload["error_code"] == "UNSUPPORTED_BINARY_CHANGE"


def test_analyze_idempotent(client):
    metadata = {
        "provider": "github",
        "repo": "example/repo",
        "pr_id": "123",
        "head_sha": "abc",
        "base_sha": "def",
        "trigger_source": "ci",
    }
    response1 = client.post("/analyze", json={"diff_text": VALID_DIFF, "metadata": metadata})
    response2 = client.post("/analyze", json={"diff_text": VALID_DIFF, "metadata": metadata})
    assert response1.status_code == 202
    assert response2.status_code == 202
    assert response1.json()["analysis_id"] == response2.json()["analysis_id"]


def test_webhook_signature_invalid(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", "secret")
    monkeypatch.setattr(settings, "webhook_provider", "github")

    payload = {"diff_text": VALID_DIFF}
    response = client.post(
        "/webhook",
        data=json.dumps(payload),
        headers={"X-Hub-Signature-256": "sha256=invalid", "Content-Type": "application/json"},
    )
    assert response.status_code == 401
    assert response.json()["error_code"] == "UNAUTHORIZED"

def signed_headers(body, secret="fixture-only-secret"):
    signature = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return {"X-Hub-Signature-256": "sha256=" + signature, "Content-Type": "application/json"}


def test_webhook_requires_configuration(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", None)
    response = client.post("/webhook", json={"diff_text": VALID_DIFF})
    assert response.status_code == 503
    assert response.json()["error_code"] == "WEBHOOK_NOT_CONFIGURED"


def test_webhook_rejects_unknown_provider(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", "fixture-only-secret")
    monkeypatch.setattr(settings, "webhook_provider", "unknown")
    response = client.post("/webhook", json={"diff_text": VALID_DIFF})
    assert response.status_code == 503


def test_signed_webhook_accepts_valid_diff(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", "fixture-only-secret")
    monkeypatch.setattr(settings, "webhook_provider", "github")
    body = json.dumps({"diff_text": VALID_DIFF}).encode()
    response = client.post("/webhook", content=body, headers=signed_headers(body))
    assert response.status_code == 202
    assert response.json()["normalized_stats"]["lines_added"] == 2


def test_webhook_authenticates_before_json_parsing(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", "fixture-only-secret")
    monkeypatch.setattr(settings, "webhook_provider", "github")
    malformed = b'{"fixture":'
    response = client.post("/webhook", content=malformed, headers={"Content-Type": "application/json"})
    assert response.status_code == 401
    response = client.post("/webhook", content=malformed, headers=signed_headers(malformed))
    assert response.status_code == 400
    assert response.json()["error_code"] == "INVALID_JSON"
    array = b'[]'
    response = client.post("/webhook", content=array, headers=signed_headers(array))
    assert response.status_code == 400
    assert response.json()["error_code"] == "INVALID_JSON"


def test_webhook_rejects_wrong_content_type(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", "fixture-only-secret")
    monkeypatch.setattr(settings, "webhook_provider", "github")
    body = json.dumps({"diff_text": VALID_DIFF}).encode()
    headers = signed_headers(body)
    headers["Content-Type"] = "text/plain"
    response = client.post("/webhook", content=body, headers=headers)
    assert response.status_code == 415


def test_webhook_limits_entire_envelope_before_parsing(client, monkeypatch):
    monkeypatch.setattr(settings, "webhook_secret", "fixture-only-secret")
    monkeypatch.setattr(settings, "webhook_provider", "github")
    monkeypatch.setattr(settings, "max_diff_bytes", 10)
    body = b"x" * (6 * 10 + 65536 + 1)
    response = client.post("/webhook", content=body, headers=signed_headers(body))
    assert response.status_code == 413
    assert response.json()["error_code"] == "DIFF_TOO_LARGE"

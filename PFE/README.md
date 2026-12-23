# Diff Import Service (F1)

This service implements F1: import a Git unified diff, validate it, normalize it, and create an analysis job that only targets the delta.

## API Usage

### POST /analyze

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "diff_text": "diff --git a/app.js b/app.js\nindex e69de29..4b825dc 100644\n--- a/app.js\n+++ b/app.js\n@@ -0,0 +1,2 @@\n+console.log(\"hi\");\n+console.log(\"bye\");\n",
    "metadata": {
      "provider": "github",
      "repo": "example/repo",
      "pr_id": "123",
      "head_sha": "abc",
      "base_sha": "def",
      "trigger_source": "ci"
    }
  }'
```

Response (202):

```json
{
  "analysis_id": "01hzy...",
  "status": "queued",
  "received_at": "2026-02-06T10:20:30Z",
  "normalized_stats": {
    "files_changed": 1,
    "lines_added": 2,
    "lines_deleted": 0,
    "has_binary": false,
    "has_renames": false,
    "has_deletions": false
  }
}
```

### GET /analysis/{analysis_id}

```bash
curl http://localhost:8000/analysis/01hzy...
```

### POST /webhook

```bash
curl -X POST http://localhost:8000/webhook \
  -H "Content-Type: application/json" \
  -H "X-Hub-Signature-256: sha256=<signature>" \
  -d '{
    "diff_text": "diff --git a/app.js b/app.js\n...",
    "provider": "github",
    "repository": {"name": "example/repo", "id": 1}
  }'
```

Webhook authentication is mandatory. Set a strong random `WEBHOOK_SECRET` and select `WEBHOOK_PROVIDER=github` or `gitlab`. Unconfigured/unsupported authentication returns 503. GitHub requires the SHA-256 HMAC in `X-Hub-Signature-256`; GitLab requires the configured token in `X-Gitlab-Token`. Legacy SHA-1 signatures are rejected. Requests must use `application/json`. The JSON envelope is bounded to six times `MAX_DIFF_BYTES` plus 64 KiB, and the existing diff limits still apply.

## Error Codes

| HTTP | error_code | Meaning |
|---|---|---|
| 400 | DIFF_EMPTY | Missing or empty diff |
| 400 | DIFF_INVALID_FORMAT | Not a unified diff |
| 400 | ENCODING_ERROR | Non-UTF-8 input |
| 413 | DIFF_TOO_LARGE | Exceeds size or line limit |
| 422 | UNSUPPORTED_BINARY_CHANGE | Binary diffs not supported |
| 401 | UNAUTHORIZED | Invalid webhook signature |
| 503 | WEBHOOK_NOT_CONFIGURED | Webhook authentication unavailable |
| 415 | INVALID_CONTENT_TYPE | Unsupported webhook media type |
| 400 | INVALID_JSON | Malformed or non-object webhook JSON |
| 404 | NOT_FOUND | Unknown analysis_id |

## Configuration

Environment variables:

- `DB_URL` (default: `sqlite+pysqlite:///./app.db`)
- `MAX_DIFF_BYTES` (default: `1048576`)
- `MAX_DIFF_LINES` (default: `20000`)
- `ALLOW_BINARY` (default: `false`)
- `SIMULATE_WORKER` (default: `false`)
- `WEBHOOK_SECRET` (required for webhook ingestion; keep outside source control)
- `WEBHOOK_PROVIDER` (default: `github`)
- `STORE_DIFF` (default: `false`)

## Notes on Design Choices

- Idempotency key is computed from provider + repo + pr_id + head_sha + base_sha. If metadata is missing, it falls back to a hash of the normalized diff (manual mode).
- Diff content is not stored by default. Only hash + stats are persisted (safer). A future `STORE_DIFF` flag can enable storage.
- Binary diffs are rejected by default (`ALLOW_BINARY=false`).
- Logging avoids printing raw diff content.
- The manual analysis and status endpoints are still unauthenticated; run this sample locally and do not expose it or use confidential diffs until application authorization is implemented.

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Tests

```bash
pytest
```

import datetime as dt
import logging
import json
import time
from typing import Any, Dict, Optional

from fastapi import BackgroundTasks, Depends, FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.config import settings
from app.db import SessionLocal, get_db, init_db
from app.repositories import AnalysisRepository
from app.schemas import (
    AnalyzeRequest,
    AnalyzeResponse,
    AnalysisStatusResponse,
    ErrorResponse,
)
from app.services.diff_import import DiffImportError, DiffImportService
from app.utils import verify_webhook_signature

logging.basicConfig(level=logging.INFO)

app = FastAPI(title=settings.app_name, version="0.1.0")


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.exception_handler(DiffImportError)
def diff_import_error_handler(request: Request, exc: DiffImportError):
    payload = ErrorResponse(
        error_code=exc.error_code,
        message=exc.message,
        details=exc.details or None,
    )
    return JSONResponse(status_code=exc.status_code, content=payload.dict(exclude_none=True))


def _isoformat(dt_value: dt.datetime) -> str:
    return dt_value.replace(microsecond=0).isoformat() + "Z"


def _simulate_worker(analysis_id: str) -> None:
    db = SessionLocal()
    repo = AnalysisRepository(db)
    repo.update_status(analysis_id, "running")
    time.sleep(0.01)
    repo.update_status(analysis_id, "completed")
    db.close()


def _build_metadata_from_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    repo = None
    if isinstance(payload.get("repository"), dict):
        repo = {
            "name": payload["repository"].get("name"),
            "url": payload["repository"].get("html_url") or payload["repository"].get("web_url"),
            "id": str(payload["repository"].get("id")) if payload["repository"].get("id") else None,
        }

    pr = payload.get("pull_request") or payload.get("merge_request")
    pr_id = None
    if isinstance(pr, dict):
        pr_id = pr.get("number") or pr.get("iid") or pr.get("id")

    metadata = {
        "repo": repo or payload.get("repo"),
        "provider": settings.webhook_provider.lower(),
        "pr_id": pr_id,
        "base_branch": payload.get("base_branch"),
        "base_sha": payload.get("base_sha") or payload.get("before"),
        "head_sha": payload.get("head_sha") or payload.get("after"),
        "author": payload.get("sender", {}).get("login") if isinstance(payload.get("sender"), dict) else None,
        "commit_message": payload.get("commit_message"),
        "timestamp": payload.get("timestamp") or payload.get("created_at"),
        "trigger_source": "webhook",
    }

    return {k: v for k, v in metadata.items() if v is not None}


def _fetch_diff_stub(payload: Dict[str, Any]) -> str:
    raise DiffImportError(
        error_code="DIFF_EMPTY",
        message="diff_text missing and fetch not configured.",
        status_code=400,
    )


@app.post("/analyze", response_model=AnalyzeResponse, status_code=status.HTTP_202_ACCEPTED)
def analyze(
    request: AnalyzeRequest,
    background_tasks: BackgroundTasks,
    db=Depends(get_db),
):
    repo = AnalysisRepository(db)
    service = DiffImportService(repo)

    metadata = request.metadata.dict(exclude_none=True) if request.metadata else None
    analysis = service.import_diff(request.diff_text, metadata, request.idempotency_key)

    if settings.simulate_worker and analysis.status == "queued":
        background_tasks.add_task(_simulate_worker, analysis.analysis_id)

    response = AnalyzeResponse(
        analysis_id=analysis.analysis_id,
        status=analysis.status,
        received_at=_isoformat(analysis.created_at),
        normalized_stats=analysis.normalized_stats,
    )
    return response


@app.get("/analysis/{analysis_id}", response_model=AnalysisStatusResponse)
def get_analysis_status(analysis_id: str, db=Depends(get_db)):
    repo = AnalysisRepository(db)
    analysis = repo.get_by_id(analysis_id)
    if not analysis:
        payload = ErrorResponse(
            error_code="NOT_FOUND",
            message="analysis_id not found.",
        )
        return JSONResponse(status_code=404, content=payload.dict(exclude_none=True))

    response = AnalysisStatusResponse(
        analysis_id=analysis.analysis_id,
        status=analysis.status,
        created_at=_isoformat(analysis.created_at),
        updated_at=_isoformat(analysis.updated_at),
        metadata=analysis.metadata_json,
        normalized_stats=analysis.normalized_stats,
        error=analysis.error,
    )
    return response


@app.post("/webhook", response_model=AnalyzeResponse, status_code=status.HTTP_202_ACCEPTED)
async def webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    db=Depends(get_db),
):
    provider = (settings.webhook_provider or "").lower()
    if not settings.webhook_secret or not settings.webhook_secret.strip() or provider not in {"github", "gitlab"}:
        raise DiffImportError(
            error_code="WEBHOOK_NOT_CONFIGURED",
            message="Webhook authentication is not configured.",
            status_code=503,
        )

    # Bound the entire JSON envelope before parsing. Escaped characters can
    # occupy up to six bytes each; allow another 64 KiB for metadata.
    max_body_bytes = 6 * settings.max_diff_bytes + 65536
    raw_body = bytearray()
    async for chunk in request.stream():
        if len(raw_body) + len(chunk) > max_body_bytes:
            raise DiffImportError(
                error_code="DIFF_TOO_LARGE",
                message="Webhook request exceeds size limit.",
                status_code=413,
            )
        raw_body.extend(chunk)

    if not verify_webhook_signature(
        bytes(raw_body),
        {k.lower(): v for k, v in request.headers.items()},
        provider,
        settings.webhook_secret,
    ):
        raise DiffImportError(
            error_code="UNAUTHORIZED",
            message="Invalid webhook signature.",
            status_code=401,
        )

    content_type = request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
    if content_type != "application/json":
        raise DiffImportError(
            error_code="INVALID_CONTENT_TYPE",
            message="Webhook requires application/json.",
            status_code=415,
        )

    try:
        payload = json.loads(raw_body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError):
        raise DiffImportError(
            error_code="INVALID_JSON",
            message="Webhook requires valid JSON.",
            status_code=400,
        )
    if not isinstance(payload, dict):
        raise DiffImportError(
            error_code="INVALID_JSON",
            message="Webhook payload must be an object.",
            status_code=400,
        )

    diff_text = payload.get("diff_text") or payload.get("diff") or payload.get("patch")
    if not diff_text:
        diff_text = _fetch_diff_stub(payload)

    metadata = _build_metadata_from_payload(payload)

    repo = AnalysisRepository(db)
    service = DiffImportService(repo)
    analysis = service.import_diff(diff_text, metadata, payload.get("idempotency_key"))

    if settings.simulate_worker and analysis.status == "queued":
        background_tasks.add_task(_simulate_worker, analysis.analysis_id)

    response = AnalyzeResponse(
        analysis_id=analysis.analysis_id,
        status=analysis.status,
        received_at=_isoformat(analysis.created_at),
        normalized_stats=analysis.normalized_stats,
    )
    return response

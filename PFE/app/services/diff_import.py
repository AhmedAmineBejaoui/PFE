import hashlib
import logging
import os
import re
from dataclasses import asdict, dataclass
from typing import Any, Dict, Optional

from sqlalchemy.exc import IntegrityError

from app.config import settings
from app.models import Analysis
from app.repositories import AnalysisRepository


LOGGER = logging.getLogger("diff_import")


@dataclass
class DiffStats:
    files_changed: int
    lines_added: int
    lines_deleted: int
    has_binary: bool
    has_renames: bool
    has_deletions: bool


class DiffImportError(Exception):
    def __init__(
        self,
        error_code: str,
        message: str,
        status_code: int = 400,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.error_code = error_code
        self.message = message
        self.status_code = status_code
        self.details = details or {}


class DiffImportService:
    def __init__(self, repo: AnalysisRepository) -> None:
        self.repo = repo
        self.max_diff_bytes = settings.max_diff_bytes
        self.max_diff_lines = settings.max_diff_lines
        self.allow_binary = settings.allow_binary

    def import_diff(
        self,
        diff_text: Any,
        metadata: Optional[Dict[str, Any]] = None,
        idempotency_key: Optional[str] = None,
    ) -> Analysis:
        normalized = self.normalize_diff(diff_text)
        self.validate_diff(normalized)
        stats = self.extract_stats(normalized)

        if stats.has_binary and not self.allow_binary:
            raise DiffImportError(
                error_code="UNSUPPORTED_BINARY_CHANGE",
                message="Binary diffs are not supported.",
                status_code=422,
            )

        diff_hash = self.compute_hash(normalized)
        idem_key = self.compute_idempotency_key(metadata, idempotency_key, diff_hash)

        existing = self.repo.get_by_idempotency_key(idem_key)
        if existing:
            return existing

        analysis = Analysis(
            analysis_id=self.generate_analysis_id(),
            idempotency_key=idem_key,
            status="queued",
            metadata_json=metadata,
            normalized_stats=asdict(stats),
            diff_hash=diff_hash,
        )

        try:
            created = self.repo.create(analysis)
        except IntegrityError:
            created = self.repo.get_by_idempotency_key(idem_key)
            if created:
                return created
            raise

        LOGGER.info(
            "analysis queued",
            extra={
                "analysis_id": created.analysis_id,
                "files_changed": stats.files_changed,
                "lines_added": stats.lines_added,
                "lines_deleted": stats.lines_deleted,
                "trigger_source": (metadata or {}).get("trigger_source"),
            },
        )
        return created

    def validate_diff(self, diff_text: str) -> None:
        if diff_text is None:
            raise DiffImportError(
                error_code="DIFF_EMPTY",
                message="diff_text is required.",
            )

        if not diff_text.strip():
            raise DiffImportError(
                error_code="DIFF_EMPTY",
                message="Diff is empty.",
            )

        diff_bytes = diff_text.encode("utf-8")
        if len(diff_bytes) > self.max_diff_bytes:
            raise DiffImportError(
                error_code="DIFF_TOO_LARGE",
                message="Diff exceeds size limit.",
                status_code=413,
                details={"max_bytes": self.max_diff_bytes, "actual_bytes": len(diff_bytes)},
            )

        lines = diff_text.split("\n")
        if len(lines) > self.max_diff_lines:
            raise DiffImportError(
                error_code="DIFF_TOO_LARGE",
                message="Diff exceeds line limit.",
                status_code=413,
                details={"max_lines": self.max_diff_lines, "actual_lines": len(lines)},
            )

        if not self.is_unified_diff(diff_text):
            raise DiffImportError(
                error_code="DIFF_INVALID_FORMAT",
                message="Expected unified diff (git diff / git show / patch .diff).",
            )

    def normalize_diff(self, diff_text: Any) -> str:
        if isinstance(diff_text, bytes):
            try:
                diff_text = diff_text.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise DiffImportError(
                    error_code="ENCODING_ERROR",
                    message="Diff must be UTF-8 encoded.",
                    status_code=400,
                    details={"error": str(exc)},
                )
        if not isinstance(diff_text, str):
            raise DiffImportError(
                error_code="DIFF_INVALID_FORMAT",
                message="diff_text must be a string.",
            )

        normalized = diff_text.replace("\r\n", "\n").replace("\r", "\n")
        return normalized

    def extract_stats(self, diff_text: str) -> DiffStats:
        files = set()
        lines_added = 0
        lines_deleted = 0
        has_binary = False
        has_renames = False
        has_deletions = False

        for line in diff_text.split("\n"):
            if line.startswith("diff --git "):
                parts = line.split()
                if len(parts) >= 4:
                    b_path = parts[3]
                    if b_path.startswith("b/"):
                        b_path = b_path[2:]
                    files.add(b_path)
            elif line.startswith("+++ "):
                path = line[4:].strip()
                if path.startswith("b/"):
                    path = path[2:]
                if path and path != "/dev/null":
                    files.add(path)
            elif line.startswith("--- "):
                path = line[4:].strip()
                if path.startswith("a/"):
                    path = path[2:]
                if path and path != "/dev/null":
                    files.add(path)

            if line.startswith("rename from") or line.startswith("rename to"):
                has_renames = True
            if line.startswith("deleted file mode"):
                has_deletions = True

            if line.startswith("Binary files") or "GIT binary patch" in line:
                has_binary = True

            if line.startswith("+") and not line.startswith("+++"):
                lines_added += 1
            elif line.startswith("-") and not line.startswith("---"):
                lines_deleted += 1

        return DiffStats(
            files_changed=len(files),
            lines_added=lines_added,
            lines_deleted=lines_deleted,
            has_binary=has_binary,
            has_renames=has_renames,
            has_deletions=has_deletions,
        )

    def compute_hash(self, diff_text: str) -> str:
        return hashlib.sha256(diff_text.encode("utf-8")).hexdigest()

    def compute_idempotency_key(
        self,
        metadata: Optional[Dict[str, Any]],
        provided_key: Optional[str],
        diff_hash: str,
    ) -> str:
        if provided_key:
            return provided_key

        meta = metadata or {}
        provider = (meta.get("provider") or "unknown").lower()

        repo = meta.get("repo")
        if isinstance(repo, dict):
            repo_value = repo.get("id") or repo.get("name") or repo.get("url") or "unknown"
        else:
            repo_value = repo or "unknown"

        pr_id = meta.get("pr_id") or ""
        head_sha = meta.get("head_sha") or meta.get("commit_sha") or ""
        base_sha = meta.get("base_sha") or ""

        if not any([repo_value != "unknown", pr_id, head_sha, base_sha]):
            raw_key = f"manual:{diff_hash}"
        else:
            raw_key = f"{provider}|{repo_value}|{pr_id}|{head_sha}|{base_sha}"

        return hashlib.sha256(raw_key.encode("utf-8")).hexdigest()

    def generate_analysis_id(self) -> str:
        return hashlib.sha256(os.urandom(32)).hexdigest()[:26]

    def is_unified_diff(self, diff_text: str) -> bool:
        patterns = [
            r"^diff --git ",
            r"^--- ",
            r"^\+\+\+ ",
            r"^@@",
        ]
        for pattern in patterns:
            if re.search(pattern, diff_text, re.MULTILINE):
                return True
        return False

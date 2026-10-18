from typing import Any, Dict, Optional, Union

from pydantic import BaseModel, Field


class RepoInfo(BaseModel):
    name: Optional[str] = None
    url: Optional[str] = None
    id: Optional[str] = None


class AnalyzeMetadata(BaseModel):
    repo: Optional[Union[RepoInfo, str]] = None
    provider: Optional[str] = Field(default=None, description="github|gitlab|bitbucket")
    pr_id: Optional[Union[str, int]] = None
    base_branch: Optional[str] = None
    base_sha: Optional[str] = None
    head_sha: Optional[str] = None
    author: Optional[str] = None
    commit_message: Optional[str] = None
    timestamp: Optional[str] = None
    trigger_source: Optional[str] = Field(default=None, description="manual|ci|webhook")


class AnalyzeRequest(BaseModel):
    diff_text: str
    metadata: Optional[AnalyzeMetadata] = None
    idempotency_key: Optional[str] = None


class NormalizedStats(BaseModel):
    files_changed: int
    lines_added: int
    lines_deleted: int
    has_binary: bool
    has_renames: bool
    has_deletions: bool


class AnalyzeResponse(BaseModel):
    analysis_id: str
    status: str
    received_at: str
    normalized_stats: Optional[NormalizedStats] = None


class AnalysisStatusResponse(BaseModel):
    analysis_id: str
    status: str
    created_at: str
    updated_at: str
    metadata: Optional[Dict[str, Any]] = None
    normalized_stats: Optional[Dict[str, Any]] = None
    error: Optional[Dict[str, Any]] = None


class ErrorResponse(BaseModel):
    error_code: str
    message: str
    details: Optional[Dict[str, Any]] = None

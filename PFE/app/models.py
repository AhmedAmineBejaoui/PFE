import datetime as dt

from sqlalchemy import Column, String, DateTime, JSON, UniqueConstraint

from app.db import Base


class Analysis(Base):
    __tablename__ = "analyses"
    __table_args__ = (UniqueConstraint("idempotency_key", name="uq_analyses_idempotency_key"),)

    analysis_id = Column(String(64), primary_key=True, index=True)
    idempotency_key = Column(String(128), nullable=False, index=True)
    status = Column(String(16), nullable=False)
    created_at = Column(DateTime(timezone=True), default=dt.datetime.utcnow, nullable=False)
    updated_at = Column(DateTime(timezone=True), default=dt.datetime.utcnow, nullable=False)
    metadata_json = Column("metadata", JSON, nullable=True)
    normalized_stats = Column(JSON, nullable=True)
    diff_hash = Column(String(64), nullable=False)
    error = Column(JSON, nullable=True)

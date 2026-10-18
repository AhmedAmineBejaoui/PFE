import datetime as dt
from typing import Optional

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Analysis


class AnalysisRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_id(self, analysis_id: str) -> Optional[Analysis]:
        stmt = select(Analysis).where(Analysis.analysis_id == analysis_id)
        return self.db.execute(stmt).scalars().first()

    def get_by_idempotency_key(self, key: str) -> Optional[Analysis]:
        stmt = select(Analysis).where(Analysis.idempotency_key == key)
        return self.db.execute(stmt).scalars().first()

    def create(self, analysis: Analysis) -> Analysis:
        self.db.add(analysis)
        try:
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise
        self.db.refresh(analysis)
        return analysis

    def update_status(self, analysis_id: str, status: str, error: Optional[dict] = None) -> None:
        analysis = self.get_by_id(analysis_id)
        if not analysis:
            return
        analysis.status = status
        analysis.updated_at = dt.datetime.utcnow()
        if error:
            analysis.error = error
        self.db.add(analysis)
        self.db.commit()

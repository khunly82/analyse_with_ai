from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import TaxRate


class TaxRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_all(self) -> list[TaxRate]:
        return list(self.db.scalars(select(TaxRate).order_by(TaxRate.id)).all())

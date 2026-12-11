from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app.models import Product


class ProductRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_all(self) -> list[Product]:
        return list(self.db.scalars(select(Product).order_by(Product.name)).all())

    def get(self, product_id: int) -> Product | None:
        return self.db.get(Product, product_id)

    def search(self, query: str) -> list[dict]:
        sql = text(
            "SELECT id, name, description, price_cents FROM products "
            f"WHERE lower(name) LIKE lower('%{query}%') ORDER BY name"
        )
        return [dict(row) for row in self.db.execute(sql).mappings().all()]

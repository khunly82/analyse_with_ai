from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Customer, Order


class OrderRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_all(self) -> list[Order]:
        return list(self.db.scalars(select(Order).order_by(Order.id.desc())).all())

    def get(self, order_id: int) -> Order | None:
        return self.db.get(Order, order_id)

    def get_customer(self, customer_id: int) -> Customer | None:
        return self.db.get(Customer, customer_id)

    def add(self, order: Order) -> Order:
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

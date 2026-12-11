from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.tax_repository import TaxRepository
from app.services.order_service import OrderService
from app.services.product_service import ProductService
from app.services.tax_service import TaxService


def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    return ProductService(ProductRepository(db))


def get_order_service(db: Session = Depends(get_db)) -> OrderService:
    return OrderService(
        OrderRepository(db),
        ProductRepository(db),
        TaxService(TaxRepository(db)),
    )

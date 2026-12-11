from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import OrderItem, Product
from app.schemas import TopProduct

router = APIRouter(prefix="/stats", tags=["stats"])


@router.get("/top-products", response_model=list[TopProduct])
def top_products(limit: int = 5, db: Session = Depends(get_db)):
    units = func.sum(OrderItem.quantity).label("units_sold")
    rows = db.execute(
        select(Product.name, units)
        .join(OrderItem, OrderItem.product_id == Product.id)
        .group_by(Product.id, Product.name)
        .order_by(units.desc())
        .limit(limit)
    ).all()
    return [TopProduct(product_name=name, units_sold=sold) for name, sold in rows]

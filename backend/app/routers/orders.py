from fastapi import APIRouter, Depends, HTTPException

from app.dependencies import get_order_service
from app.schemas import OrderCreate, OrderDetail, OrderSummary
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["orders"])


@router.get("", response_model=list[OrderSummary])
def list_orders(service: OrderService = Depends(get_order_service)):
    return service.list_orders()


@router.get("/{order_id}", response_model=OrderDetail)
def get_order(order_id: int, service: OrderService = Depends(get_order_service)):
    order = service.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Commande introuvable")
    return order


@router.post("", response_model=OrderDetail, status_code=201)
def create_order(payload: OrderCreate, service: OrderService = Depends(get_order_service)):
    order = service.create_order(payload)
    if order is None:
        raise HTTPException(status_code=404, detail="Client ou produit introuvable")
    return order

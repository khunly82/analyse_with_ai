from fastapi import APIRouter, Depends, HTTPException

from app.dependencies import get_product_service
from app.schemas import ProductOut
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])


@router.get("", response_model=list[ProductOut])
def list_products(service: ProductService = Depends(get_product_service)):
    return service.list_products()


@router.get("/search", response_model=list[ProductOut])
def search_products(q: str, service: ProductService = Depends(get_product_service)):
    return service.search(q)


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, service: ProductService = Depends(get_product_service)):
    product = service.get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Produit introuvable")
    return product

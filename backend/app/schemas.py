from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str
    price_cents: int


class OrderItemOut(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    unit_price_cents: int
    line_total_cents: int


class OrderSummary(BaseModel):
    id: int
    customer_name: str
    created_at: datetime
    item_count: int
    total_cents: int


class OrderDetail(BaseModel):
    id: int
    customer_name: str
    created_at: datetime
    status: str
    billing_country: str
    shipping_country: str
    discount_percent: int
    items: list[OrderItemOut]
    subtotal_cents: int
    discount_cents: int
    vat_cents: int
    total_cents: int


class OrderItemIn(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class OrderCreate(BaseModel):
    customer_id: int
    billing_country: str = Field(min_length=2, max_length=2)
    shipping_country: str = Field(min_length=2, max_length=2)
    discount_percent: int = Field(default=0, ge=0, le=100)
    items: list[OrderItemIn]


class TopProduct(BaseModel):
    product_name: str
    units_sold: int

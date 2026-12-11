from app.models import Order, OrderItem
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository
from app.schemas import OrderCreate, OrderDetail, OrderItemOut, OrderSummary
from app.services.pricing_service import Totals, compute_totals
from app.services.tax_service import DEFAULT_RATE_PERCENT, TaxService


class OrderService:
    def __init__(
        self,
        orders: OrderRepository,
        products: ProductRepository,
        taxes: TaxService,
    ) -> None:
        self.orders = orders
        self.products = products
        self.taxes = taxes

    def list_orders(self) -> list[OrderSummary]:
        rates = self.taxes.rates_by_country()
        summaries = []
        for order in self.orders.list_all():
            totals = self._totals(order, rates)
            summaries.append(
                OrderSummary(
                    id=order.id,
                    customer_name=order.customer.name,
                    created_at=order.created_at,
                    item_count=sum(item.quantity for item in order.items),
                    total_cents=totals.total_cents,
                )
            )
        return summaries

    def get_order(self, order_id: int) -> OrderDetail | None:
        order = self.orders.get(order_id)
        if order is None:
            return None
        return self._detail(order, self.taxes.rates_by_country())

    def create_order(self, payload: OrderCreate) -> OrderDetail | None:
        customer = self.orders.get_customer(payload.customer_id)
        if customer is None:
            return None
        order = Order(
            customer_id=customer.id,
            billing_country=payload.billing_country.upper(),
            shipping_country=payload.shipping_country.upper(),
            discount_percent=payload.discount_percent,
        )
        for item in payload.items:
            product = self.products.get(item.product_id)
            if product is None:
                return None
            order.items.append(
                OrderItem(
                    product_id=product.id,
                    quantity=item.quantity,
                    unit_price_cents=product.price_cents,
                )
            )
        saved = self.orders.add(order)
        return self._detail(saved, self.taxes.rates_by_country())

    def _totals(self, order: Order, rates: dict[str, int]) -> Totals:
        rate = rates.get(order.billing_country, DEFAULT_RATE_PERCENT)
        line_totals = [item.quantity * item.unit_price_cents for item in order.items]
        return compute_totals(line_totals, order.discount_percent, rate)

    def _detail(self, order: Order, rates: dict[str, int]) -> OrderDetail:
        totals = self._totals(order, rates)
        return OrderDetail(
            id=order.id,
            customer_name=order.customer.name,
            created_at=order.created_at,
            status=order.status,
            billing_country=order.billing_country,
            shipping_country=order.shipping_country,
            discount_percent=order.discount_percent,
            items=[
                OrderItemOut(
                    product_id=item.product_id,
                    product_name=item.product.name,
                    quantity=item.quantity,
                    unit_price_cents=item.unit_price_cents,
                    line_total_cents=item.quantity * item.unit_price_cents,
                )
                for item in order.items
            ],
            subtotal_cents=totals.subtotal_cents,
            discount_cents=totals.discount_cents,
            vat_cents=totals.vat_cents,
            total_cents=totals.total_cents,
        )

from app.repositories.product_repository import ProductRepository
from app.schemas import ProductOut


class ProductService:
    def __init__(self, repository: ProductRepository) -> None:
        self.repository = repository

    def list_products(self) -> list[ProductOut]:
        return [ProductOut.model_validate(p) for p in self.repository.list_all()]

    def get_product(self, product_id: int) -> ProductOut | None:
        product = self.repository.get(product_id)
        return ProductOut.model_validate(product) if product else None

    def search(self, query: str) -> list[ProductOut]:
        return [ProductOut(**row) for row in self.repository.search(query)]

from sqlalchemy.orm import Session
from app.models.loan_product import LoanProduct
from app.schemas.product_schema import ProductCreate, ProductUpdate
from app.repositories.product_repository import ProductRepository
from app.exceptions.custom_exceptions import NotFoundError

class ProductService:
    def __init__(self, db: Session):
        self.repo = ProductRepository(db)

    def create(self, data: ProductCreate) -> LoanProduct:
        product = LoanProduct(**data.model_dump())
        return self.repo.create(product)

    def list(self, skip: int = 0, limit: int = 10) -> list[LoanProduct]:
        return self.repo.list(skip, limit)

    def get(self, product_id: int) -> LoanProduct:
        product = self.repo.get(product_id)
        if not product:
            raise NotFoundError("Loan product not found")
        return product

    def update(self, product_id: int, data: ProductUpdate) -> LoanProduct:
        product = self.get(product_id)
        payload = data.model_dump(exclude_unset=True)
        for k, v in payload.items():
            setattr(product, k, v)
        return self.repo.update(product)

    def delete(self, product_id: int) -> None:
        product = self.get(product_id)
        self.repo.delete(product)
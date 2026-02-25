from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.loan_product import LoanProduct

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, product_id: int) -> LoanProduct | None:
        return self.db.get(LoanProduct, product_id)

    def create(self, product: LoanProduct) -> LoanProduct:
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def list(self, skip: int = 0, limit: int = 10) -> list[LoanProduct]:
        stmt = select(LoanProduct).offset(skip).limit(limit)
        return list(self.db.scalars(stmt).all())

    def update(self, product: LoanProduct) -> LoanProduct:
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product: LoanProduct) -> None:
        self.db.delete(product)
        self.db.commit()